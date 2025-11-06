# 🚀 AI Model Performance Benchmarking Suite

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PyTorch 2.0+](https://img.shields.io/badge/PyTorch-2.0+-orange.svg)](https://pytorch.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A comprehensive, production-ready tool for automated benchmarking of deep learning models across multiple GPU types and environments. This suite provides detailed metrics including latency, throughput, memory usage, and energy efficiency.

## 📖 Overview

The **AI Model Performance Benchmarking Suite** is a powerful, easy-to-use tool designed for researchers, engineers, and data scientists who need to evaluate and compare the performance of deep learning models. Whether you're selecting models for production deployment, optimizing inference performance, or comparing hardware configurations, this suite provides comprehensive metrics and beautiful visualizations to help you make informed decisions.

### Key Highlights

- 🎯 **Production-Ready**: Battle-tested code with comprehensive error handling
- 📊 **Interactive Dashboard**: Beautiful web interface for viewing all benchmark results
- 🔧 **Highly Configurable**: YAML-based configuration for easy customization
- 📈 **Comprehensive Metrics**: Latency, throughput, memory, GPU utilization, energy consumption
- 🚀 **Multi-Model Support**: Vision models (ResNet, VGG, etc.) and NLP models (BERT, GPT-2, etc.)
- ⚡ **GPU Monitoring**: Real-time GPU metrics collection with NVIDIA NVML
- 📝 **Multiple Output Formats**: JSON, CSV, HTML reports with interactive visualizations

## ✨ Features

- **Interactive Dashboard**: Beautiful web dashboard to view all reports in one place - auto-opens in browser!
- **Multi-Model Support**: Benchmark vision models (ResNet, VGG, etc.) and NLP models (BERT, GPT-2, etc.)
- **Comprehensive Metrics**: 
  - Latency (mean, median, percentiles)
  - Throughput (samples/second)
  - Memory usage (allocated, reserved, peak)
  - GPU utilization
  - Power consumption and energy efficiency
  - Temperature monitoring
- **Multiple Configurations**: Test across different batch sizes and precisions (FP32, FP16)
- **GPU Detection**: Automatic detection and monitoring of NVIDIA GPUs
- **Rich Reports**: Generate JSON, CSV, and HTML reports with interactive visualizations
- **Easy Configuration**: YAML-based configuration for easy customization
- **Professional Visualizations**: Matplotlib/Seaborn plots for performance analysis

## 📋 Requirements

- Python 3.8+
- PyTorch 2.0+
- NVIDIA GPU with CUDA support (optional, can run on CPU)
- NVIDIA drivers and CUDA toolkit

## 🔧 Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd "Benchmark identifier Project"
# Or if the folder name has spaces, use quotes:
cd "Benchmark identifier Project"
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## 🚀 Quick Start

### Basic Usage

Run benchmarks with default configuration:
```bash
python main.py
```

### List Available GPUs

Check your system's GPU configuration:
```bash
python main.py --list-gpus
```

### Quick Benchmark

Run a quick benchmark with reduced iterations:
```bash
python main.py --quick
```

### Custom Configuration

Use a custom configuration file:
```bash
python main.py --config my_config.yaml
```

### Specify Output Directory

Save results to a specific directory:
```bash
python main.py --output-dir ./my_results
```

## ⚙️ Configuration

Edit `config.yaml` to customize benchmarking parameters:

```yaml
# Models to benchmark
models:
  - name: "resnet50"
    type: "vision"
    source: "torchvision"
    input_shape: [1, 3, 224, 224]
  - name: "bert-base-uncased"
    type: "nlp"
    source: "huggingface"
    max_length: 128

# Benchmark settings
benchmark:
  warmup_iterations: 10
  measurement_iterations: 100
  batch_sizes: [1, 4, 8, 16, 32]
  precision: ["fp32", "fp16"]
  enable_cuda: true
  enable_cpu: false

# Metrics to collect
metrics:
  latency: true
  throughput: true
  memory_usage: true
  gpu_utilization: true
  energy_consumption: true
  power_draw: true

# Output settings
output:
  save_results: true
  results_dir: "./results"
  format: ["json", "csv", "html"]
  plot_graphs: true
  verbose: true
```

## 📊 Output Reports

The suite generates three types of reports:

1. **JSON Report**: Machine-readable format with all metrics
2. **CSV Report**: Tabular format for easy analysis in Excel/Pandas
3. **HTML Report**: Interactive web-based report with beautiful styling
4. **Interactive Dashboard**: All reports in one beautiful interface (auto-opens!)

### 🎨 Interactive Dashboard

After benchmarking, a beautiful dashboard automatically opens in your browser showing:
- Summary statistics for all reports
- Interactive report cards with key metrics
- Quick access to detailed reports
- Image gallery for all charts
- Compare multiple benchmark runs

**View Dashboard Anytime:**
```bash
python view_dashboard.py
```

Or open directly: `results/dashboard.html`

See [DASHBOARD_GUIDE.md](DASHBOARD_GUIDE.md) for full features!

### Visualization Plots

- Latency vs Batch Size comparison
- Throughput comparison across models
- Memory usage analysis
- Energy efficiency comparison

## 📁 Project Structure

```
Benchmark identifier Project/
├── src/                          # Core source code
│   ├── __init__.py
│   ├── gpu_monitor.py            # GPU detection and monitoring (NVML)
│   ├── model_loader.py           # Model loading for vision/NLP models
│   ├── metrics_collector.py      # Performance metrics collection
│   ├── benchmark_runner.py       # Core benchmarking engine
│   ├── report_generator.py       # Report generation and visualization
│   ├── dashboard_generator.py    # Interactive dashboard generator
│   └── cli.py                    # Command-line interface
│
├── examples/                      # Example scripts and configurations
│   ├── custom_benchmark.py       # Programmatic usage example
│   ├── compare_models.py        # Model comparison script
│   ├── nlp_benchmark.yaml        # NLP models configuration
│   └── vision_benchmark.yaml      # Vision models configuration
│
├── tests/                         # Unit tests
│   ├── test_gpu_monitor.py       # GPU monitoring tests
│   └── test_metrics_collector.py # Metrics collection tests
│
├── utils/                         # Utility scripts
│   ├── analyze_results.py        # Results analysis tool
│   └── export_csv.py             # Format conversion utilities
│
├── web/                           # Web dashboard (optional)
│   └── app.py                    # Flask web application
│
├── config.yaml                    # Default configuration
├── main.py                        # Main entry point
├── view_dashboard.py              # Dashboard viewer
├── requirements.txt               # Python dependencies
├── setup.py                       # Package installation script
├── README.md                      # This file
├── QUICKSTART.md                  # Quick start guide
├── INSTALL.md                     # Detailed installation guide
├── DASHBOARD_GUIDE.md             # Dashboard usage guide
└── PROJECT_SUMMARY.md             # Project overview
```

## 🔬 Metrics Explained

### Latency Metrics
- **Mean**: Average inference time
- **Median**: 50th percentile latency
- **P95/P99**: 95th/99th percentile latency (tail latency)
- **Min/Max**: Fastest and slowest inference times

### Throughput
- Samples processed per second
- Higher is better

### Memory Usage
- **Allocated**: Memory actively used by tensors
- **Reserved**: Memory reserved by PyTorch
- **Peak**: Maximum memory usage during benchmark

### Energy Metrics
- **Power Draw**: Average GPU power consumption (Watts)
- **Energy Consumed**: Total energy used during benchmark (Joules)

## 🎯 Use Cases

1. **Model Selection**: Compare different models for production deployment
2. **Hardware Evaluation**: Test models across different GPU types
3. **Optimization Analysis**: Measure impact of optimizations (quantization, pruning)
4. **Batch Size Tuning**: Find optimal batch size for your use case
5. **Cost Estimation**: Estimate cloud GPU costs based on energy consumption
6. **CI/CD Integration**: Automated performance regression testing

## 🔍 Advanced Usage

### Adding Custom Models

1. Create a new model configuration in `config.yaml`:
```yaml
models:
  - name: "my_custom_model"
    type: "custom"
    source: "custom"
```

2. Implement custom loader in `src/model_loader.py`:
```python
class CustomModelLoader(ModelLoader):
    def load_model(self, model_config):
        # Your model loading logic
        pass
    
    def prepare_input(self, model_config, device):
        # Your input preparation logic
        pass
```

### Continuous Monitoring

For long-running benchmarks, the suite automatically monitors GPU metrics in the background at 100ms intervals.

## 🐛 Troubleshooting

### NVML Initialization Failed
- Install NVIDIA drivers
- Ensure `pynvml` package is installed: `pip install pynvml`

### CUDA Out of Memory
- Reduce batch sizes in configuration
- Use FP16 precision instead of FP32
- Close other GPU-using applications

### Model Download Errors
- Check internet connection
- Some HuggingFace models may require authentication
- Ensure sufficient disk space

## 📈 Performance Tips

1. **Warmup Iterations**: Increase warmup iterations for more stable results
2. **Measurement Iterations**: Use 100+ iterations for statistical significance
3. **FP16 Precision**: Can provide 2-3x speedup on modern GPUs
4. **Batch Size**: Larger batches improve throughput but increase latency

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Additional model loaders (TensorFlow, ONNX)
- Multi-GPU benchmarking
- Distributed training benchmarks
- AMD GPU support
- Cloud platform integration

## 📝 License

MIT License - feel free to use in commercial projects

## 🙏 Acknowledgments

Built with:
- PyTorch
- NVIDIA Management Library (NVML)
- HuggingFace Transformers
- Matplotlib/Seaborn for visualizations

## 📧 Support

For issues and questions, please open a GitHub issue or contact the maintainers.

## 🌟 Star History

If you find this project useful, please consider giving it a star ⭐ on GitHub!

## 📸 Screenshots

*Add screenshots of the dashboard and example reports here*

## 🔗 Related Projects

- [PyTorch](https://pytorch.org/) - Deep learning framework
- [HuggingFace Transformers](https://huggingface.co/transformers/) - NLP models
- [TorchVision](https://pytorch.org/vision/) - Vision models

---

**Happy Benchmarking! 🎉**

---

## 📄 Additional Documentation

- [Quick Start Guide](QUICKSTART.md) - Get started in 5 minutes
- [Installation Guide](INSTALL.md) - Detailed installation instructions
- [Dashboard Guide](DASHBOARD_GUIDE.md) - Interactive dashboard features
- [Project Summary](PROJECT_SUMMARY.md) - Technical overview
- [GitHub Description](GITHUB_DESCRIPTION.md) - Repository description details
