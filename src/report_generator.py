"""
Report Generator Module
Generates reports and visualizations from benchmark results
"""

import json
import os
from typing import List, Dict, Any
from datetime import datetime
import pandas as pd

from .metrics_collector import BenchmarkMetrics


class ReportGenerator:
    """Generate benchmark reports in various formats"""
    
    def __init__(self, results: List[BenchmarkMetrics], output_dir: str = "./results"):
        self.results = results
        self.output_dir = output_dir
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
    
    def _get_results_dataframe(self) -> pd.DataFrame:
        """Convert results to pandas DataFrame"""
        data = [result.to_dict() for result in self.results]
        return pd.DataFrame(data)
    
    def save_json(self) -> str:
        """Save results as JSON"""
        output_path = os.path.join(self.output_dir, f"benchmark_results_{self.timestamp}.json")
        
        results_dict = {
            'timestamp': self.timestamp,
            'num_benchmarks': len(self.results),
            'results': [result.to_dict() for result in self.results]
        }
        
        with open(output_path, 'w') as f:
            json.dump(results_dict, f, indent=2)
        
        print(f"JSON report saved to: {output_path}")
        return output_path
    
    def save_csv(self) -> str:
        """Save results as CSV"""
        output_path = os.path.join(self.output_dir, f"benchmark_results_{self.timestamp}.csv")
        
        df = self._get_results_dataframe()
        df.to_csv(output_path, index=False)
        
        print(f"CSV report saved to: {output_path}")
        return output_path
    
    def save_html(self) -> str:
        """Save results as HTML with interactive tables"""
        output_path = os.path.join(self.output_dir, f"benchmark_report_{self.timestamp}.html")
        
        df = self._get_results_dataframe()
        
        html_template = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Model Benchmark Report - {self.timestamp}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 12px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            padding: 40px;
        }}
        h1 {{
            color: #2d3748;
            text-align: center;
            margin-bottom: 10px;
            font-size: 2.5em;
        }}
        .subtitle {{
            text-align: center;
            color: #718096;
            margin-bottom: 30px;
            font-size: 1.1em;
        }}
        .summary {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }}
        .summary-card {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 25px;
            border-radius: 10px;
            color: white;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        }}
        .summary-card h3 {{
            margin: 0 0 10px 0;
            font-size: 0.9em;
            opacity: 0.9;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        .summary-card .value {{
            font-size: 2em;
            font-weight: bold;
            margin: 0;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
            font-size: 0.9em;
        }}
        th {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            text-align: left;
            font-weight: 600;
            text-transform: uppercase;
            font-size: 0.85em;
            letter-spacing: 0.5px;
        }}
        td {{
            padding: 12px 15px;
            border-bottom: 1px solid #e2e8f0;
        }}
        tr:hover {{
            background-color: #f7fafc;
        }}
        tr:last-child td {{
            border-bottom: none;
        }}
        .metric-good {{
            color: #38a169;
            font-weight: 600;
        }}
        .metric-bad {{
            color: #e53e3e;
            font-weight: 600;
        }}
        .section {{
            margin-top: 40px;
        }}
        .section-title {{
            font-size: 1.8em;
            color: #2d3748;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 3px solid #667eea;
        }}
        .footer {{
            text-align: center;
            margin-top: 50px;
            padding-top: 20px;
            border-top: 2px solid #e2e8f0;
            color: #718096;
            font-size: 0.9em;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 AI Model Benchmark Report</h1>
        <div class="subtitle">Generated on {datetime.now().strftime("%B %d, %Y at %H:%M:%S")}</div>
        
        <div class="summary">
            <div class="summary-card">
                <h3>Total Benchmarks</h3>
                <div class="value">{len(self.results)}</div>
            </div>
            <div class="summary-card">
                <h3>Models Tested</h3>
                <div class="value">{len(df['model_name'].unique())}</div>
            </div>
            <div class="summary-card">
                <h3>Configurations</h3>
                <div class="value">{len(df[['batch_size', 'precision']].drop_duplicates())}</div>
            </div>
            <div class="summary-card">
                <h3>Avg Throughput</h3>
                <div class="value">{df['throughput'].mean():.1f}</div>
                <small>samples/sec</small>
            </div>
        </div>
        
        <div class="section">
            <h2 class="section-title">📊 Detailed Results</h2>
            {df.to_html(index=False, classes='table', border=0)}
        </div>
        
        <div class="footer">
            <p>AI Model Performance Benchmarking Suite v1.0</p>
            <p>Automated benchmarking across multiple GPU types and environments</p>
        </div>
    </div>
</body>
</html>
"""
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_template)
        
        print(f"HTML report saved to: {output_path}")
        return output_path
    
    def generate_plots(self) -> List[str]:
        """Generate visualization plots"""
        try:
            import matplotlib.pyplot as plt
            import seaborn as sns
            
            sns.set_style("whitegrid")
            plot_paths = []
            
            df = self._get_results_dataframe()
            
            # 1. Latency comparison across models and batch sizes
            plt.figure(figsize=(12, 6))
            for model in df['model_name'].unique():
                model_data = df[df['model_name'] == model]
                plt.plot(model_data['batch_size'], model_data['latency_mean'], 
                        marker='o', label=model, linewidth=2)
            plt.xlabel('Batch Size', fontsize=12)
            plt.ylabel('Latency (ms)', fontsize=12)
            plt.title('Model Latency vs Batch Size', fontsize=14, fontweight='bold')
            plt.legend()
            plt.grid(True, alpha=0.3)
            path = os.path.join(self.output_dir, f"latency_comparison_{self.timestamp}.png")
            plt.savefig(path, dpi=300, bbox_inches='tight')
            plt.close()
            plot_paths.append(path)
            
            # 2. Throughput comparison
            plt.figure(figsize=(12, 6))
            models = df['model_name'].unique()
            x_pos = range(len(models))
            throughputs = [df[df['model_name'] == m]['throughput'].mean() for m in models]
            bars = plt.bar(x_pos, throughputs, color=plt.cm.viridis(range(len(models))))
            plt.xlabel('Model', fontsize=12)
            plt.ylabel('Throughput (samples/sec)', fontsize=12)
            plt.title('Average Throughput by Model', fontsize=14, fontweight='bold')
            plt.xticks(x_pos, models, rotation=45, ha='right')
            
            # Add value labels on bars
            for bar in bars:
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2., height,
                        f'{height:.1f}', ha='center', va='bottom')
            
            plt.tight_layout()
            path = os.path.join(self.output_dir, f"throughput_comparison_{self.timestamp}.png")
            plt.savefig(path, dpi=300, bbox_inches='tight')
            plt.close()
            plot_paths.append(path)
            
            # 3. Memory usage comparison
            if 'memory_peak' in df.columns and df['memory_peak'].sum() > 0:
                plt.figure(figsize=(12, 6))
                for model in df['model_name'].unique():
                    model_data = df[df['model_name'] == model]
                    plt.plot(model_data['batch_size'], model_data['memory_peak'], 
                            marker='s', label=model, linewidth=2)
                plt.xlabel('Batch Size', fontsize=12)
                plt.ylabel('Peak Memory (MB)', fontsize=12)
                plt.title('Memory Usage vs Batch Size', fontsize=14, fontweight='bold')
                plt.legend()
                plt.grid(True, alpha=0.3)
                path = os.path.join(self.output_dir, f"memory_usage_{self.timestamp}.png")
                plt.savefig(path, dpi=300, bbox_inches='tight')
                plt.close()
                plot_paths.append(path)
            
            # 4. Energy efficiency (if available)
            if 'energy_consumed' in df.columns and df['energy_consumed'].sum() > 0:
                plt.figure(figsize=(10, 6))
                energy_data = df.groupby('model_name')['energy_consumed'].mean()
                bars = plt.bar(range(len(energy_data)), energy_data.values, 
                              color=plt.cm.plasma(range(len(energy_data))))
                plt.xlabel('Model', fontsize=12)
                plt.ylabel('Average Energy Consumed (J)', fontsize=12)
                plt.title('Energy Efficiency Comparison', fontsize=14, fontweight='bold')
                plt.xticks(range(len(energy_data)), energy_data.index, rotation=45, ha='right')
                
                for bar in bars:
                    height = bar.get_height()
                    plt.text(bar.get_x() + bar.get_width()/2., height,
                            f'{height:.1f}J', ha='center', va='bottom')
                
                plt.tight_layout()
                path = os.path.join(self.output_dir, f"energy_efficiency_{self.timestamp}.png")
                plt.savefig(path, dpi=300, bbox_inches='tight')
                plt.close()
                plot_paths.append(path)
            
            print(f"Generated {len(plot_paths)} visualization plots")
            return plot_paths
            
        except Exception as e:
            print(f"Warning: Failed to generate plots: {e}")
            return []
    
    def generate_summary(self) -> Dict[str, Any]:
        """Generate summary statistics"""
        df = self._get_results_dataframe()
        
        summary = {
            'total_benchmarks': len(self.results),
            'models_tested': df['model_name'].unique().tolist(),
            'devices_used': df['device'].unique().tolist(),
            'batch_sizes': df['batch_size'].unique().tolist(),
            'precisions': df['precision'].unique().tolist(),
            'statistics': {
                'latency': {
                    'mean': float(df['latency_mean'].mean()),
                    'min': float(df['latency_mean'].min()),
                    'max': float(df['latency_mean'].max())
                },
                'throughput': {
                    'mean': float(df['throughput'].mean()),
                    'min': float(df['throughput'].min()),
                    'max': float(df['throughput'].max())
                },
                'memory_peak': {
                    'mean': float(df['memory_peak'].mean()),
                    'min': float(df['memory_peak'].min()),
                    'max': float(df['memory_peak'].max())
                }
            }
        }
        
        # Add energy statistics if available
        if 'energy_consumed' in df.columns and df['energy_consumed'].sum() > 0:
            summary['statistics']['energy'] = {
                'mean': float(df['energy_consumed'].mean()),
                'total': float(df['energy_consumed'].sum())
            }
        
        return summary
    
    def generate_all_reports(self):
        """Generate all report formats"""
        print("\n" + "="*70)
        print("GENERATING REPORTS")
        print("="*70 + "\n")
        
        # Save reports
        self.save_json()
        self.save_csv()
        self.save_html()
        
        # Generate plots
        plots = self.generate_plots()
        
        # Print summary
        summary = self.generate_summary()
        print(f"\n{'='*70}")
        print("SUMMARY")
        print("="*70)
        print(f"Total Benchmarks: {summary['total_benchmarks']}")
        print(f"Models Tested: {', '.join(summary['models_tested'])}")
        print(f"Average Latency: {summary['statistics']['latency']['mean']:.2f} ms")
        print(f"Average Throughput: {summary['statistics']['throughput']['mean']:.2f} samples/sec")
        print(f"Average Memory Peak: {summary['statistics']['memory_peak']['mean']:.2f} MB")
        
        if 'energy' in summary['statistics']:
            print(f"Total Energy Consumed: {summary['statistics']['energy']['total']:.2f} J")
        
        print(f"\nAll reports saved to: {self.output_dir}")
        print("="*70)
