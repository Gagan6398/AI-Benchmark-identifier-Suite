"""
Example: Model Comparison Script
Compare different models for a specific use case
"""

import sys
sys.path.append('..')

import pandas as pd
from src.benchmark_runner import BenchmarkRunner


def compare_models():
    """Compare multiple vision models"""
    
    models_to_compare = [
        'resnet18', 'resnet34', 'resnet50',
        'mobilenet_v2', 'efficientnet_b0'
    ]
    
    config = {
        'models': [
            {
                'name': model,
                'type': 'vision',
                'source': 'torchvision',
                'input_shape': [1, 3, 224, 224]
            }
            for model in models_to_compare
        ],
        'benchmark': {
            'warmup_iterations': 10,
            'measurement_iterations': 100,
            'batch_sizes': [1],  # Single sample inference
            'precision': ['fp32', 'fp16'],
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
            'results_dir': './comparison_results',
            'format': ['json', 'csv'],
            'plot_graphs': False,
            'verbose': False
        }
    }
    
    print("Comparing models for single-image inference...")
    print(f"Models: {', '.join(models_to_compare)}\n")
    
    runner = BenchmarkRunner(config)
    results = runner.run_benchmarks()
    
    # Create comparison table
    data = []
    for result in results:
        data.append({
            'Model': result.model_name,
            'Precision': result.precision,
            'Latency (ms)': f"{result.latency_mean:.2f}",
            'Throughput (fps)': f"{result.throughput:.2f}",
            'Memory (MB)': f"{result.memory_peak:.2f}",
            'Power (W)': f"{result.power_draw_mean:.2f}",
            'Energy (J)': f"{result.energy_consumed:.2f}"
        })
    
    df = pd.DataFrame(data)
    print("\n" + "="*80)
    print("MODEL COMPARISON RESULTS")
    print("="*80)
    print(df.to_string(index=False))
    print("="*80)
    
    # Find best models
    fp32_results = [r for r in results if r.precision == 'fp32']
    if fp32_results:
        fastest = min(fp32_results, key=lambda x: x.latency_mean)
        most_efficient = min(fp32_results, key=lambda x: x.energy_consumed)
        
        print(f"\n🏆 Fastest Model (FP32): {fastest.model_name}")
        print(f"   Latency: {fastest.latency_mean:.2f} ms")
        
        print(f"\n⚡ Most Energy Efficient (FP32): {most_efficient.model_name}")
        print(f"   Energy: {most_efficient.energy_consumed:.2f} J")


if __name__ == "__main__":
    compare_models()
