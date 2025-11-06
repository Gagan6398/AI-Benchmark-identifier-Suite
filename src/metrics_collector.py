"""
Metrics Collector Module
Collects and aggregates performance metrics during benchmarking
"""

import time
import numpy as np
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, asdict, field
from collections import defaultdict


@dataclass
class BenchmarkMetrics:
    """Container for benchmark metrics"""
    model_name: str
    device: str
    batch_size: int
    precision: str
    
    # Latency metrics (milliseconds)
    latency_mean: float = 0.0
    latency_median: float = 0.0
    latency_std: float = 0.0
    latency_min: float = 0.0
    latency_max: float = 0.0
    latency_p50: float = 0.0
    latency_p95: float = 0.0
    latency_p99: float = 0.0
    
    # Throughput metrics
    throughput: float = 0.0  # samples per second
    
    # Memory metrics (MB)
    memory_allocated: float = 0.0
    memory_reserved: float = 0.0
    memory_peak: float = 0.0
    
    # GPU metrics
    gpu_utilization_mean: float = 0.0
    gpu_utilization_max: float = 0.0
    temperature_mean: float = 0.0
    temperature_max: float = 0.0
    
    # Energy metrics
    power_draw_mean: float = 0.0  # Watts
    power_draw_max: float = 0.0
    energy_consumed: float = 0.0  # Joules
    
    # Additional info
    num_iterations: int = 0
    total_time: float = 0.0
    warmup_iterations: int = 0
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return asdict(self)


class MetricsCollector:
    """Collect and aggregate benchmark metrics"""
    
    def __init__(self, model_name: str, device: str, batch_size: int, precision: str):
        self.model_name = model_name
        self.device = device
        self.batch_size = batch_size
        self.precision = precision
        
        # Storage for raw measurements
        self.latencies: List[float] = []
        self.gpu_metrics: List[Dict[str, float]] = []
        self.memory_snapshots: List[Dict[str, float]] = []
        
        self.start_time: Optional[float] = None
        self.end_time: Optional[float] = None
        self.warmup_iterations: int = 0
    
    def start(self):
        """Start timing"""
        self.start_time = time.time()
    
    def end(self):
        """End timing"""
        self.end_time = time.time()
    
    def record_latency(self, latency_ms: float):
        """Record a latency measurement"""
        self.latencies.append(latency_ms)
    
    def record_gpu_metrics(self, metrics: Dict[str, float]):
        """Record GPU metrics"""
        self.gpu_metrics.append(metrics)
    
    def record_memory(self, allocated_mb: float, reserved_mb: float, peak_mb: float):
        """Record memory usage"""
        self.memory_snapshots.append({
            'allocated': allocated_mb,
            'reserved': reserved_mb,
            'peak': peak_mb
        })
    
    def compute_metrics(self) -> BenchmarkMetrics:
        """Compute aggregated metrics"""
        if not self.latencies:
            raise ValueError("No latency measurements recorded")
        
        latencies_array = np.array(self.latencies)
        
        # Compute latency statistics
        latency_mean = float(np.mean(latencies_array))
        latency_median = float(np.median(latencies_array))
        latency_std = float(np.std(latencies_array))
        latency_min = float(np.min(latencies_array))
        latency_max = float(np.max(latencies_array))
        latency_p50 = float(np.percentile(latencies_array, 50))
        latency_p95 = float(np.percentile(latencies_array, 95))
        latency_p99 = float(np.percentile(latencies_array, 99))
        
        # Compute throughput
        total_time = self.end_time - self.start_time if self.end_time and self.start_time else sum(self.latencies) / 1000.0
        total_samples = len(self.latencies) * self.batch_size
        throughput = total_samples / total_time if total_time > 0 else 0.0
        
        # Compute memory statistics
        memory_allocated = 0.0
        memory_reserved = 0.0
        memory_peak = 0.0
        if self.memory_snapshots:
            memory_allocated = float(np.mean([m['allocated'] for m in self.memory_snapshots]))
            memory_reserved = float(np.mean([m['reserved'] for m in self.memory_snapshots]))
            memory_peak = float(np.max([m['peak'] for m in self.memory_snapshots]))
        
        # Compute GPU statistics
        gpu_utilization_mean = 0.0
        gpu_utilization_max = 0.0
        temperature_mean = 0.0
        temperature_max = 0.0
        power_draw_mean = 0.0
        power_draw_max = 0.0
        energy_consumed = 0.0
        
        if self.gpu_metrics:
            utilizations = [m.get('utilization', 0) for m in self.gpu_metrics]
            temperatures = [m.get('temperature', 0) for m in self.gpu_metrics]
            power_draws = [m.get('power_draw', 0) for m in self.gpu_metrics]
            
            gpu_utilization_mean = float(np.mean(utilizations)) if utilizations else 0.0
            gpu_utilization_max = float(np.max(utilizations)) if utilizations else 0.0
            temperature_mean = float(np.mean(temperatures)) if temperatures else 0.0
            temperature_max = float(np.max(temperatures)) if temperatures else 0.0
            power_draw_mean = float(np.mean(power_draws)) if power_draws else 0.0
            power_draw_max = float(np.max(power_draws)) if power_draws else 0.0
            
            # Estimate energy consumption (Power * Time)
            # Assuming uniform sampling intervals
            if len(power_draws) > 1 and total_time > 0:
                time_per_sample = total_time / len(power_draws)
                energy_consumed = sum(power_draws) * time_per_sample
        
        return BenchmarkMetrics(
            model_name=self.model_name,
            device=self.device,
            batch_size=self.batch_size,
            precision=self.precision,
            latency_mean=latency_mean,
            latency_median=latency_median,
            latency_std=latency_std,
            latency_min=latency_min,
            latency_max=latency_max,
            latency_p50=latency_p50,
            latency_p95=latency_p95,
            latency_p99=latency_p99,
            throughput=throughput,
            memory_allocated=memory_allocated,
            memory_reserved=memory_reserved,
            memory_peak=memory_peak,
            gpu_utilization_mean=gpu_utilization_mean,
            gpu_utilization_max=gpu_utilization_max,
            temperature_mean=temperature_mean,
            temperature_max=temperature_max,
            power_draw_mean=power_draw_mean,
            power_draw_max=power_draw_max,
            energy_consumed=energy_consumed,
            num_iterations=len(self.latencies),
            total_time=total_time,
            warmup_iterations=self.warmup_iterations
        )
