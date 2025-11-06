"""
Utility script to analyze and compare benchmark results
"""

import json
import pandas as pd
import argparse
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns


def load_json_results(json_path: str) -> pd.DataFrame:
    """Load benchmark results from JSON file"""
    with open(json_path, 'r') as f:
        data = json.load(f)
    
    results = data['results']
    return pd.DataFrame(results)


def analyze_single_result(json_path: str):
    """Analyze a single benchmark result file"""
    df = load_json_results(json_path)
    
    print("\n" + "="*80)
    print(f"ANALYSIS: {json_path}")
    print("="*80)
    
    print(f"\nTotal Benchmarks: {len(df)}")
    print(f"Models: {', '.join(df['model_name'].unique())}")
    print(f"Devices: {', '.join(df['device'].unique())}")
    print(f"Batch Sizes: {sorted(df['batch_size'].unique())}")
    print(f"Precisions: {', '.join(df['precision'].unique())}")
    
    print("\n" + "-"*80)
    print("PERFORMANCE SUMMARY")
    print("-"*80)
    
    # Group by model
    for model in df['model_name'].unique():
        model_df = df[df['model_name'] == model]
        print(f"\n{model}:")
        print(f"  Average Latency: {model_df['latency_mean'].mean():.2f} ms")
        print(f"  Average Throughput: {model_df['throughput'].mean():.2f} samples/sec")
        print(f"  Peak Memory: {model_df['memory_peak'].max():.2f} MB")
        
        if model_df['energy_consumed'].sum() > 0:
            print(f"  Total Energy: {model_df['energy_consumed'].sum():.2f} J")
    
    # Best configurations
    print("\n" + "-"*80)
    print("BEST CONFIGURATIONS")
    print("-"*80)
    
    fastest = df.loc[df['latency_mean'].idxmin()]
    highest_throughput = df.loc[df['throughput'].idxmax()]
    most_efficient = df.loc[df['energy_consumed'].idxmin()] if df['energy_consumed'].sum() > 0 else None
    
    print(f"\n⚡ Fastest Configuration:")
    print(f"   Model: {fastest['model_name']}")
    print(f"   Batch Size: {fastest['batch_size']}")
    print(f"   Precision: {fastest['precision']}")
    print(f"   Latency: {fastest['latency_mean']:.2f} ms")
    
    print(f"\n🚀 Highest Throughput:")
    print(f"   Model: {highest_throughput['model_name']}")
    print(f"   Batch Size: {highest_throughput['batch_size']}")
    print(f"   Precision: {highest_throughput['precision']}")
    print(f"   Throughput: {highest_throughput['throughput']:.2f} samples/sec")
    
    if most_efficient is not None:
        print(f"\n🌱 Most Energy Efficient:")
        print(f"   Model: {most_efficient['model_name']}")
        print(f"   Batch Size: {most_efficient['batch_size']}")
        print(f"   Precision: {most_efficient['precision']}")
        print(f"   Energy: {most_efficient['energy_consumed']:.2f} J")


def compare_results(json_paths: list):
    """Compare multiple benchmark results"""
    dfs = []
    labels = []
    
    for path in json_paths:
        df = load_json_results(path)
        df['source'] = Path(path).stem
        dfs.append(df)
        labels.append(Path(path).stem)
    
    combined_df = pd.concat(dfs, ignore_index=True)
    
    print("\n" + "="*80)
    print("COMPARING BENCHMARK RESULTS")
    print("="*80)
    
    print(f"\nComparing {len(json_paths)} result files:")
    for i, label in enumerate(labels):
        print(f"  {i+1}. {label}")
    
    # Compare metrics
    print("\n" + "-"*80)
    print("METRIC COMPARISON")
    print("-"*80)
    
    comparison = combined_df.groupby('source').agg({
        'latency_mean': 'mean',
        'throughput': 'mean',
        'memory_peak': 'max',
        'energy_consumed': 'sum'
    }).round(2)
    
    print("\n", comparison)
    
    # Statistical comparison
    print("\n" + "-"*80)
    print("STATISTICAL COMPARISON")
    print("-"*80)
    
    for metric in ['latency_mean', 'throughput']:
        print(f"\n{metric}:")
        stats = combined_df.groupby('source')[metric].describe()[['mean', 'std', 'min', 'max']]
        print(stats.round(2))
    
    # Visualize comparison
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    
    # Latency comparison
    combined_df.boxplot(column='latency_mean', by='source', ax=axes[0, 0])
    axes[0, 0].set_title('Latency Distribution')
    axes[0, 0].set_ylabel('Latency (ms)')
    
    # Throughput comparison
    combined_df.boxplot(column='throughput', by='source', ax=axes[0, 1])
    axes[0, 1].set_title('Throughput Distribution')
    axes[0, 1].set_ylabel('Throughput (samples/sec)')
    
    # Memory comparison
    combined_df.boxplot(column='memory_peak', by='source', ax=axes[1, 0])
    axes[1, 0].set_title('Memory Usage Distribution')
    axes[1, 0].set_ylabel('Peak Memory (MB)')
    
    # Energy comparison
    if combined_df['energy_consumed'].sum() > 0:
        combined_df.boxplot(column='energy_consumed', by='source', ax=axes[1, 1])
        axes[1, 1].set_title('Energy Consumption Distribution')
        axes[1, 1].set_ylabel('Energy (J)')
    else:
        axes[1, 1].text(0.5, 0.5, 'No energy data available', 
                       ha='center', va='center', transform=axes[1, 1].transAxes)
    
    plt.suptitle('Benchmark Results Comparison')
    plt.tight_layout()
    
    output_path = 'comparison_analysis.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"\nComparison chart saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Analyze and compare benchmark results"
    )
    
    parser.add_argument(
        'files',
        nargs='+',
        help='JSON result files to analyze'
    )
    
    parser.add_argument(
        '--compare',
        action='store_true',
        help='Compare multiple result files'
    )
    
    args = parser.parse_args()
    
    if len(args.files) == 1 and not args.compare:
        analyze_single_result(args.files[0])
    else:
        compare_results(args.files)


if __name__ == "__main__":
    main()
