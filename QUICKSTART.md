# Quick Start Guide

Get up and running with the AI Model Benchmarking Suite in 5 minutes!

## Prerequisites

- Python 3.8+
- NVIDIA GPU with CUDA support (optional but recommended)
- 10GB free disk space

## Installation

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Verify Setup

```bash
python main.py --list-gpus
```

You should see your system information and GPU details.

## Your First Benchmark

### Option 1: Quick Test (2 minutes)

Run a quick benchmark with reduced iterations:

```bash
python main.py --quick
```

This will:
- Benchmark ResNet50, BERT, and GPT-2
- Test with batch sizes 1, 4, 8, 16, 32
- Use both FP32 and FP16 precision
- Generate HTML, CSV, and JSON reports
- Create visualization plots

Results will be saved in `./results/` directory.

### Option 2: Custom Benchmark

Edit `config.yaml` to select your models and settings then run:

```bash
python main.py
```

## Understanding Results

### HTML Report

Open `results/benchmark_report_TIMESTAMP.html` in your browser to see summary statistics and detailed metrics.

### Key Metrics

- **Latency**: Time to process one batch (lower is better)
- **Throughput**: Samples processed per second (higher is better)
- **Memory Peak**: Maximum GPU memory used
- **Energy**: Total energy consumed (lower is better)

## Common Use Cases

### Compare Different Models

Edit config.yaml to include multiple models, then run benchmarks.

### Find Optimal Batch Size

Set different batch_sizes in config.yaml to find the sweet spot.

### Test FP16 vs FP32

Set precision: ["fp32", "fp16"] in config.yaml for comparison.

## Next Steps

- Check the [README.md](README.md) for detailed documentation
- Explore example scripts in `examples/` directory
- Customize `config.yaml` for your use case
- Use utility scripts in `utils/` to analyze results
