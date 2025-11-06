"""
Example: Custom Benchmark Script
Demonstrates how to use the benchmarking suite programmatically
"""

import sys
sys.path.append('..')

from src.benchmark_runner import BenchmarkRunner
from src.report_generator import ReportGenerator


def main():
    # Define custom configuration
    config = {
        'models': [
            {
                'name': 'resnet18',
                'type': 'vision',
                'source': 'torchvision',
                'input_shape': [1, 3, 224, 224]
            },
            {
                'name': 'resnet50',
                'type': 'vision',
                'source': 'torchvision',
                'input_shape': [1, 3, 224, 224]
            }
        ],
        'benchmark': {
            'warmup_iterations': 5,
            'measurement_iterations': 50,
            'batch_sizes': [1, 8, 16],
            'precision': ['fp32'],
            'enable_cuda': True,
            'enable_cpu': False
        },
        'metrics': {
            'latency': True,
            'throughput': True,
            'memory_usage': True,
            'gpu_utilization': True,
            'energy_consumption': True,
            'power_draw': True
        },
        'output': {
            'save_results': True,
            'results_dir': './custom_results',
            'format': ['json', 'csv', 'html'],
            'plot_graphs': True,
            'verbose': True
        }
    }
    
    print("Running custom benchmark...")
    
    # Create and run benchmarks
    runner = BenchmarkRunner(config)
    results = runner.run_benchmarks()
    
    # Generate reports
    if results:
        generator = ReportGenerator(results, config['output']['results_dir'])
        generator.generate_all_reports()
        
        # Access individual results
        print("\nIndividual Results:")
        for result in results:
            print(f"\n{result.model_name} (batch={result.batch_size}):")
            print(f"  Latency: {result.latency_mean:.2f} ms")
            print(f"  Throughput: {result.throughput:.2f} samples/sec")
            print(f"  Memory Peak: {result.memory_peak:.2f} MB")


if __name__ == "__main__":
    main()
