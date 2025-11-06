# Installation Guide

## System Requirements

### Hardware
- **Recommended**: NVIDIA GPU with CUDA support (RTX 20xx, 30xx, 40xx series or Tesla/A100)
- **Minimum**: Can run on CPU, but GPU is highly recommended for accurate benchmarking
- **RAM**: 8GB+ recommended
- **Storage**: 10GB+ for model downloads and results

### Software
- **OS**: Windows 10/11, Linux (Ubuntu 18.04+), macOS
- **Python**: 3.8 or higher
- **NVIDIA Drivers**: Latest stable version (if using GPU)
- **CUDA**: 11.7+ (if using GPU)
- **cuDNN**: 8.0+ (if using GPU)

## Installation Steps

### 1. Install Python

Download and install Python from [python.org](https://www.python.org/downloads/)

Verify installation:
```bash
python --version
# Should show Python 3.8 or higher
```

### 2. Install CUDA Toolkit (For GPU Support)

#### Windows
1. Download CUDA Toolkit from [NVIDIA's website](https://developer.nvidia.com/cuda-downloads)
2. Run the installer
3. Follow installation wizard
4. Verify installation:
```bash
nvcc --version
```

#### Linux (Ubuntu/Debian)
```bash
# Add NVIDIA package repository
wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2004/x86_64/cuda-ubuntu2004.pin
sudo mv cuda-ubuntu2004.pin /etc/apt/preferences.d/cuda-repository-pin-600
sudo apt-key adv --fetch-keys https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2004/x86_64/3bf863cc.pub
sudo add-apt-repository "deb https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2004/x86_64/ /"

# Install CUDA
sudo apt update
sudo apt install cuda

# Add to PATH
echo 'export PATH=/usr/local/cuda/bin:$PATH' >> ~/.bashrc
echo 'export LD_LIBRARY_PATH=/usr/local/cuda/lib64:$LD_LIBRARY_PATH' >> ~/.bashrc
source ~/.bashrc
```

### 3. Install NVIDIA Driver

Check current driver version:
```bash
nvidia-smi
```

If not installed or outdated:

#### Windows
Download from [NVIDIA Driver Downloads](https://www.nvidia.com/Download/index.aspx)

#### Linux
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install nvidia-driver-535  # Use latest available version

# Reboot
sudo reboot
```

### 4. Clone/Download the Project

```bash
git clone <repository-url>
cd "Benchmark identifier Project"
```

Or download and extract the ZIP file.

### 5. Create Virtual Environment (Recommended)

#### Windows
```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux/macOS
```bash
python3 -m venv venv
source venv/bin/activate
```

### 6. Install Python Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This will install:
- PyTorch with CUDA support
- Transformers (HuggingFace)
- PYNVML (GPU monitoring)
- Pandas, NumPy
- Matplotlib, Seaborn (visualization)
- And other dependencies

### 7. Verify Installation

#### Check GPU Detection
```bash
python main.py --list-gpus
```

Expected output:
```
SYSTEM INFORMATION
==================
platform: Windows-10-...
processor: Intel64 Family...
python_version: 3.10.x
cuda_available: True
cuda_version: 11.8
gpu_count: 1

GPU INFORMATION
===============
GPU 0: NVIDIA GeForce RTX 3080
  Total Memory: 10240 MB
  Compute Capability: (8, 6)
  Driver Version: 535.xx
  CUDA Version: 11.8
```

#### Run a Quick Test
```bash
python main.py --quick
```

## Troubleshooting

### Issue: "CUDA not available"

**Solution:**
1. Verify CUDA installation: `nvcc --version`
2. Reinstall PyTorch with CUDA:
```bash
pip uninstall torch torchvision
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

### Issue: "NVML initialization failed"

**Solution:**
1. Update NVIDIA drivers
2. Install pynvml: `pip install pynvml`
3. On Linux, ensure you have permissions: `sudo usermod -a -G video $USER`

### Issue: "Out of memory" errors

**Solution:**
1. Reduce batch sizes in `config.yaml`
2. Use FP16 precision instead of FP32
3. Close other applications using GPU
4. Use smaller models for testing

### Issue: HuggingFace model download fails

**Solution:**
1. Check internet connection
2. Set proxy if needed:
```bash
export HTTP_PROXY=http://proxy:port
export HTTPS_PROXY=http://proxy:port
```
3. Increase timeout in model loading code

### Issue: Import errors

**Solution:**
1. Ensure virtual environment is activated
2. Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`
3. Check Python version: `python --version` (must be 3.8+)

### Issue: Permission errors (Linux)

**Solution:**
```bash
sudo chmod +x main.py
sudo chown -R $USER:$USER .
```

## Platform-Specific Notes

### Windows
- Use PowerShell or Command Prompt
- Ensure Python is added to PATH during installation
- May need to install Visual C++ redistributables

### Linux
- Use `python3` instead of `python`
- May need `sudo` for system-wide installations
- Ensure CUDA paths are in environment variables

### macOS
- GPU benchmarking not supported (no CUDA)
- Can still benchmark on CPU
- Use Homebrew for Python installation: `brew install python@3.10`

## Verification Checklist

- [ ] Python 3.8+ installed
- [ ] NVIDIA driver installed (for GPU)
- [ ] CUDA toolkit installed (for GPU)
- [ ] Virtual environment created and activated
- [ ] Dependencies installed successfully
- [ ] `python main.py --list-gpus` shows GPU info
- [ ] Quick test runs without errors

## Next Steps

After successful installation:
1. Read the [README.md](README.md) for usage instructions
2. Customize [config.yaml](config.yaml) for your needs
3. Run your first benchmark: `python main.py`
4. Check example scripts in `examples/` directory

## Getting Help

If you encounter issues:
1. Check this troubleshooting guide
2. Review error messages carefully
3. Check PyTorch installation: `python -c "import torch; print(torch.cuda.is_available())"`
4. Check NVIDIA tools: `nvidia-smi`
5. Open an issue on GitHub with:
   - System information
   - Python version
   - CUDA version
   - Full error message
   - Steps to reproduce

## Optional: Install Jupyter Notebook

For interactive analysis:
```bash
pip install jupyter ipykernel
python -m ipykernel install --user --name benchmark-env
jupyter notebook
```

## Performance Optimization

For best results:
1. Close unnecessary applications
2. Ensure GPU is not thermal throttling
3. Use latest NVIDIA drivers
4. Enable GPU boost if available
5. Run on AC power (laptops)
6. Clean GPU fans/ensure good cooling
