"""
Benchmark Runner Module
Core benchmarking engine that orchestrates the entire process
"""

import time
import torch
import threading
from typing import Dict, Any, List, Optional
from tqdm import tqdm

from .gpu_monitor import GPUMonitor
from .model_loader import ModelFactory
from .metrics_collector import MetricsCollector, BenchmarkMetrics


class BenchmarkRunner:
    """Main benchmark runner class"""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.gpu_monitor = GPUMonitor()
        self.results: List[BenchmarkMetrics] = []
        
        # Extract settings
        self.warmup_iterations = config['benchmark'].get('warmup_iterations', 10)
        self.measurement_iterations = config['benchmark'].get('measurement_iterations', 100)
        self.batch_sizes = config['benchmark'].get('batch_sizes', [1, 4, 8, 16])
        self.precisions = config['benchmark'].get('precision', ['fp32'])
        self.enable_cuda = config['benchmark'].get('enable_cuda', True)
        self.verbose = config['output'].get('verbose', True)
        
        # GPU monitoring thread control
        self.monitoring = False
        self.monitor_thread = None
        self.gpu_metrics_buffer = []
    
    def _start_gpu_monitoring(self, gpu_index: int = 0, interval: float = 0.1):
        """Start background GPU monitoring"""
        self.monitoring = True
        self.gpu_metrics_buffer = []
        
        def monitor_loop():
            while self.monitoring:
                metric = self.gpu_monitor.get_current_metrics(gpu_index)
                if metric:
                    self.gpu_metrics_buffer.append({
                        'utilization': metric.utilization,
                        'temperature': metric.temperature,
                        'power_draw': metric.power_draw,
                        'memory_used': metric.memory_used
                    })
                time.sleep(interval)
        
        self.monitor_thread = threading.Thread(target=monitor_loop, daemon=True)
        self.monitor_thread.start()
    
    def _stop_gpu_monitoring(self):
        """Stop background GPU monitoring"""
        self.monitoring = False
        if self.monitor_thread:
            self.monitor_thread.join(timeout=1.0)
    
    def _get_device(self) -> str:
        """Get the appropriate device for benchmarking"""
        if self.enable_cuda and torch.cuda.is_available():
            return 'cuda'
        return 'cpu'
    
    def _prepare_model_precision(self, model: torch.nn.Module, precision: str) -> torch.nn.Module:
        """Prepare model with specified precision"""
        if precision.lower() == 'fp16':
            model = model.half()
        elif precision.lower() == 'fp32':
            model = model.float()
        else:
            raise ValueError(f"Unsupported precision: {precision}")
        return model
    
    def _prepare_input_precision(self, inputs: Any, precision: str) -> Any:
        """Prepare inputs with specified precision"""
        if precision.lower() == 'fp16':
            if isinstance(inputs, torch.Tensor):
                return inputs.half()
            elif isinstance(inputs, dict):
                return {k: v.half() if v.dtype == torch.float32 else v 
                       for k, v in inputs.items()}
        return inputs
    
    def _benchmark_single_config(self, model_config: Dict[str, Any], 
                                 batch_size: int, precision: str) -> BenchmarkMetrics:
        """Run benchmark for a single configuration"""
        device = self._get_device()
        model_name = model_config['name']
        
        if self.verbose:
            print(f"\n{'='*60}")
            print(f"Benchmarking: {model_name}")
            print(f"Device: {device}, Batch Size: {batch_size}, Precision: {precision}")
            print(f"{'='*60}")
        
        # Load model and prepare input
        model, sample_input = ModelFactory.load_model_with_config(model_config, device)
        model = self._prepare_model_precision(model, precision)
        model.eval()
        
        # Adjust batch size for input
        if isinstance(sample_input, torch.Tensor):
            # Replicate input to match batch size
            if sample_input.shape[0] == 1 and batch_size > 1:
                sample_input = sample_input.repeat(batch_size, *([1] * (sample_input.dim() - 1)))
        elif isinstance(sample_input, dict):
            # Handle dictionary inputs (e.g., from tokenizers)
            for key in sample_input:
                if sample_input[key].shape[0] == 1 and batch_size > 1:
                    sample_input[key] = sample_input[key].repeat(batch_size, *([1] * (sample_input[key].dim() - 1)))
        
        sample_input = self._prepare_input_precision(sample_input, precision)
        
        # Initialize metrics collector
        collector = MetricsCollector(model_name, device, batch_size, precision)
        collector.warmup_iterations = self.warmup_iterations
        
        # Warmup
        if self.verbose:
            print(f"Running {self.warmup_iterations} warmup iterations...")
        
        with torch.no_grad():
            for _ in range(self.warmup_iterations):
                if isinstance(sample_input, dict):
                    _ = model(**sample_input)
                else:
                    _ = model(sample_input)
                
                if device == 'cuda':
                    torch.cuda.synchronize()
        
        # Start GPU monitoring
        gpu_index = 0 if device == 'cuda' else -1
        if device == 'cuda':
            self._start_gpu_monitoring(gpu_index)
        
        # Benchmark iterations
        if self.verbose:
            print(f"Running {self.measurement_iterations} measurement iterations...")
            iterator = tqdm(range(self.measurement_iterations), desc="Benchmarking")
        else:
            iterator = range(self.measurement_iterations)
        
        collector.start()
        
        with torch.no_grad():
            for _ in iterator:
                # Measure latency
                start_time = time.perf_counter()
                
                if isinstance(sample_input, dict):
                    _ = model(**sample_input)
                else:
                    _ = model(sample_input)
                
                if device == 'cuda':
                    torch.cuda.synchronize()
                
                end_time = time.perf_counter()
                latency_ms = (end_time - start_time) * 1000
                
                collector.record_latency(latency_ms)
                
                # Record memory usage
                if device == 'cuda':
                    memory_allocated = torch.cuda.memory_allocated() / (1024 * 1024)
                    memory_reserved = torch.cuda.memory_reserved() / (1024 * 1024)
                    memory_peak = torch.cuda.max_memory_allocated() / (1024 * 1024)
                    collector.record_memory(memory_allocated, memory_reserved, memory_peak)
        
        collector.end()
        
        # Stop GPU monitoring and collect metrics
        if device == 'cuda':
            self._stop_gpu_monitoring()
            for gpu_metric in self.gpu_metrics_buffer:
                collector.record_gpu_metrics(gpu_metric)
        
        # Compute final metrics
        metrics = collector.compute_metrics()
        
        if self.verbose:
            print(f"\nResults:")
            print(f"  Latency (mean): {metrics.latency_mean:.2f} ms")
            print(f"  Latency (p95): {metrics.latency_p95:.2f} ms")
            print(f"  Throughput: {metrics.throughput:.2f} samples/sec")
            print(f"  Memory Peak: {metrics.memory_peak:.2f} MB")
            if metrics.power_draw_mean > 0:
                print(f"  Power Draw (mean): {metrics.power_draw_mean:.2f} W")
                print(f"  Energy Consumed: {metrics.energy_consumed:.2f} J")
        
        # Cleanup
        del model
        del sample_input
        if device == 'cuda':
            torch.cuda.empty_cache()
        
        return metrics
    
    def run_benchmarks(self) -> List[BenchmarkMetrics]:
        """Run all configured benchmarks"""
        print("\n" + "="*70)
        print("AI MODEL BENCHMARKING SUITE")
        print("="*70)
        
        # Display system information
        system_info = self.gpu_monitor.get_system_info()
        print("\nSystem Information:")
        for key, value in system_info.items():
            print(f"  {key}: {value}")
        
        # Display GPU information
        gpu_info = self.gpu_monitor.get_gpu_info()
        if gpu_info:
            print("\nGPU Information:")
            for gpu in gpu_info:
                print(f"  GPU {gpu.index}: {gpu.name}")
                print(f"    Memory: {gpu.total_memory} MB")
                print(f"    Driver: {gpu.driver_version}")
                if gpu.cuda_version:
                    print(f"    CUDA: {gpu.cuda_version}")
        else:
            print("\nNo GPUs detected. Benchmarks will run on CPU.")
        
        # Run benchmarks for each model configuration
        models = self.config.get('models', [])
        
        for model_config in models:
            for batch_size in self.batch_sizes:
                for precision in self.precisions:
                    try:
                        metrics = self._benchmark_single_config(
                            model_config, batch_size, precision
                        )
                        self.results.append(metrics)
                    except Exception as e:
                        print(f"\nError benchmarking {model_config['name']}: {e}")
                        if self.verbose:
                            import traceback
                            traceback.print_exc()
        
        print("\n" + "="*70)
        print(f"Benchmarking completed! Total runs: {len(self.results)}")
        print("="*70)
        
        return self.results
    
    def get_results(self) -> List[BenchmarkMetrics]:
        """Get benchmark results"""
        return self.results
