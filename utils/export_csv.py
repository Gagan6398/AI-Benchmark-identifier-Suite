"""
Utility to export benchmark results to various formats
"""

import json
import pandas as pd
import argparse
from pathlib import Path


def json_to_csv(json_path: str, output_path: str = None):
    """Convert JSON results to CSV"""
    with open(json_path, 'r') as f:
        data = json.load(f)
    
    df = pd.DataFrame(data['results'])
    
    if output_path is None:
        output_path = Path(json_path).with_suffix('.csv')
    
    df.to_csv(output_path, index=False)
    print(f"CSV exported to: {output_path}")


def json_to_excel(json_path: str, output_path: str = None):
    """Convert JSON results to Excel with multiple sheets"""
    with open(json_path, 'r') as f:
        data = json.load(f)
    
    df = pd.DataFrame(data['results'])
    
    if output_path is None:
        output_path = Path(json_path).with_suffix('.xlsx')
    
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        # All results
        df.to_excel(writer, sheet_name='All Results', index=False)
        
        # Summary by model
        summary = df.groupby('model_name').agg({
            'latency_mean': ['mean', 'std', 'min', 'max'],
            'throughput': ['mean', 'std', 'min', 'max'],
            'memory_peak': ['mean', 'max'],
            'energy_consumed': ['mean', 'sum']
        }).round(2)
        summary.to_excel(writer, sheet_name='Summary by Model')
        
        # Summary by batch size
        batch_summary = df.groupby('batch_size').agg({
            'latency_mean': 'mean',
            'throughput': 'mean',
            'memory_peak': 'mean'
        }).round(2)
        batch_summary.to_excel(writer, sheet_name='Summary by Batch Size')
        
        # Best configurations
        best_configs = pd.DataFrame({
            'Metric': ['Fastest', 'Highest Throughput', 'Most Efficient'],
            'Model': [
                df.loc[df['latency_mean'].idxmin(), 'model_name'],
                df.loc[df['throughput'].idxmax(), 'model_name'],
                df.loc[df['energy_consumed'].idxmin(), 'model_name'] if df['energy_consumed'].sum() > 0 else 'N/A'
            ],
            'Batch Size': [
                df.loc[df['latency_mean'].idxmin(), 'batch_size'],
                df.loc[df['throughput'].idxmax(), 'batch_size'],
                df.loc[df['energy_consumed'].idxmin(), 'batch_size'] if df['energy_consumed'].sum() > 0 else 'N/A'
            ],
            'Value': [
                f"{df['latency_mean'].min():.2f} ms",
                f"{df['throughput'].max():.2f} samples/sec",
                f"{df['energy_consumed'].min():.2f} J" if df['energy_consumed'].sum() > 0 else 'N/A'
            ]
        })
        best_configs.to_excel(writer, sheet_name='Best Configurations', index=False)
    
    print(f"Excel exported to: {output_path}")


def json_to_markdown(json_path: str, output_path: str = None):
    """Convert JSON results to Markdown table"""
    with open(json_path, 'r') as f:
        data = json.load(f)
    
    df = pd.DataFrame(data['results'])
    
    if output_path is None:
        output_path = Path(json_path).with_suffix('.md')
    
    with open(output_path, 'w') as f:
        f.write("# Benchmark Results\n\n")
        f.write(f"**Timestamp:** {data['timestamp']}\n\n")
        f.write(f"**Total Benchmarks:** {data['num_benchmarks']}\n\n")
        
        f.write("## Summary\n\n")
        f.write(df[['model_name', 'batch_size', 'precision', 'latency_mean', 
                    'throughput', 'memory_peak']].to_markdown(index=False))
        
        f.write("\n\n## Best Configurations\n\n")
        f.write(f"- **Fastest:** {df.loc[df['latency_mean'].idxmin(), 'model_name']} ")
        f.write(f"({df['latency_mean'].min():.2f} ms)\n")
        f.write(f"- **Highest Throughput:** {df.loc[df['throughput'].idxmax(), 'model_name']} ")
        f.write(f"({df['throughput'].max():.2f} samples/sec)\n")
        
        if df['energy_consumed'].sum() > 0:
            f.write(f"- **Most Efficient:** {df.loc[df['energy_consumed'].idxmin(), 'model_name']} ")
            f.write(f"({df['energy_consumed'].min():.2f} J)\n")
    
    print(f"Markdown exported to: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Export benchmark results to different formats"
    )
    
    parser.add_argument(
        'input',
        help='Input JSON file'
    )
    
    parser.add_argument(
        '--format',
        choices=['csv', 'excel', 'markdown', 'all'],
        default='csv',
        help='Output format (default: csv)'
    )
    
    parser.add_argument(
        '--output', '-o',
        help='Output file path'
    )
    
    args = parser.parse_args()
    
    if args.format == 'csv' or args.format == 'all':
        json_to_csv(args.input, args.output)
    
    if args.format == 'excel' or args.format == 'all':
        json_to_excel(args.input, args.output)
    
    if args.format == 'markdown' or args.format == 'all':
        json_to_markdown(args.input, args.output)


if __name__ == "__main__":
    main()
