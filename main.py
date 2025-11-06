"""
AI Model Performance Benchmarking Suite
Main entry point for running benchmarks
"""

import argparse
import yaml
import sys
from pathlib import Path

from src.benchmark_runner import BenchmarkRunner
from src.report_generator import ReportGenerator
from src.dashboard_generator import DashboardGenerator


def load_config(config_path: str) -> dict:
    """Load configuration from YAML file"""
    try:
        with open(config_path, 'r') as f:
            config = yaml.safe_load(f)
        return config
    except Exception as e:
        print(f"Error loading configuration: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="AI Model Performance Benchmarking Suite",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                          # Run with default config.yaml
  python main.py --config custom.yaml     # Run with custom configuration
  python main.py --list-gpus              # List available GPUs
  python main.py --quick                  # Quick benchmark with reduced iterations
        """
    )
    
    parser.add_argument(
        '--config', '-c',
        type=str,
        default='config.yaml',
        help='Path to configuration file (default: config.yaml)'
    )
    
    parser.add_argument(
        '--list-gpus',
        action='store_true',
        help='List available GPUs and exit'
    )
    
    parser.add_argument(
        '--quick',
        action='store_true',
        help='Run quick benchmark with reduced iterations'
    )
    
    parser.add_argument(
        '--output-dir', '-o',
        type=str,
        help='Override output directory for results'
    )
    
    parser.add_argument(
        '--no-plots',
        action='store_true',
        help='Skip generating visualization plots'
    )
    
    args = parser.parse_args()
    
    # List GPUs if requested
    if args.list_gpus:
        from src.gpu_monitor import GPUMonitor
        monitor = GPUMonitor()
        
        print("\n" + "="*60)
        print("SYSTEM INFORMATION")
        print("="*60)
        
        system_info = monitor.get_system_info()
        for key, value in system_info.items():
            print(f"{key}: {value}")
        
        print("\n" + "="*60)
        print("GPU INFORMATION")
        print("="*60)
        
        gpu_info = monitor.get_gpu_info()
        if gpu_info:
            for gpu in gpu_info:
                print(f"\nGPU {gpu.index}: {gpu.name}")
                print(f"  Total Memory: {gpu.total_memory} MB")
                print(f"  Compute Capability: {gpu.compute_capability}")
                print(f"  Driver Version: {gpu.driver_version}")
                if gpu.cuda_version:
                    print(f"  CUDA Version: {gpu.cuda_version}")
        else:
            print("\nNo GPUs detected.")
        
        print("\n" + "="*60)
        monitor.shutdown()
        return
    
    # Load configuration
    print(f"\nLoading configuration from: {args.config}")
    config = load_config(args.config)
    
    # Apply quick mode if requested
    if args.quick:
        print("Quick mode enabled - reducing iterations")
        config['benchmark']['warmup_iterations'] = 5
        config['benchmark']['measurement_iterations'] = 20
    
    # Override output directory if specified
    if args.output_dir:
        config['output']['results_dir'] = args.output_dir
    
    # Create output directory
    output_dir = config['output'].get('results_dir', './results')
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    # Run benchmarks
    try:
        runner = BenchmarkRunner(config)
        results = runner.run_benchmarks()
        
        if not results:
            print("\nNo benchmark results were generated.")
            return
        
        # Generate reports
        generator = ReportGenerator(results, output_dir)
        
        # Generate reports based on configuration
        output_formats = config['output'].get('format', ['json', 'csv', 'html'])
        
        if 'json' in output_formats:
            generator.save_json()
        if 'csv' in output_formats:
            generator.save_csv()
        if 'html' in output_formats:
            generator.save_html()
        
        # Generate plots if requested
        if config['output'].get('plot_graphs', True) and not args.no_plots:
            generator.generate_plots()
        
        # Print summary
        summary = generator.generate_summary()
        print("\n" + "="*70)
        print("BENCHMARK SUMMARY")
        print("="*70)
        print(f"Total Benchmarks: {summary['total_benchmarks']}")
        print(f"Models: {', '.join(summary['models_tested'])}")
        print(f"Devices: {', '.join(summary['devices_used'])}")
        print(f"\nPerformance Highlights:")
        print(f"  Average Latency: {summary['statistics']['latency']['mean']:.2f} ms")
        print(f"  Average Throughput: {summary['statistics']['throughput']['mean']:.2f} samples/sec")
        print(f"  Average Memory Peak: {summary['statistics']['memory_peak']['mean']:.2f} MB")
        
        if 'energy' in summary['statistics']:
            print(f"  Total Energy Consumed: {summary['statistics']['energy']['total']:.2f} J")
        
        print(f"\nResults saved to: {output_dir}")
        
        # Generate interactive dashboard
        print("\nGenerating interactive dashboard...")
        dashboard_gen = DashboardGenerator(output_dir)
        dashboard_path = dashboard_gen.generate_dashboard()
        
        # Open dashboard in browser
        import webbrowser
        abs_dashboard_path = Path(dashboard_path).resolve()
        webbrowser.open(f"file://{abs_dashboard_path}")
        print(f"Dashboard opened in browser: {abs_dashboard_path}")
        
        print("="*70 + "\n")
        
    except KeyboardInterrupt:
        print("\n\nBenchmarking interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\nError during benchmarking: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
