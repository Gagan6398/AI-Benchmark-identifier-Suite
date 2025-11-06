"""
Installation Verification Script
Run this to verify your installation is working correctly
"""

import sys

def check_python_version():
    """Check Python version"""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"[OK] Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"[FAIL] Python {version.major}.{version.minor}.{version.micro} (Need 3.8+)")
        return False


def check_imports():
    """Check required imports"""
    print("\nChecking required packages...")
    
    packages = {
        'torch': 'PyTorch',
        'torchvision': 'TorchVision',
        'transformers': 'HuggingFace Transformers',
        'pynvml': 'NVIDIA Management Library',
        'psutil': 'psutil',
        'numpy': 'NumPy',
        'pandas': 'Pandas',
        'matplotlib': 'Matplotlib',
        'seaborn': 'Seaborn',
        'yaml': 'PyYAML',
        'tqdm': 'tqdm'
    }
    
    all_ok = True
    for package, name in packages.items():
        try:
            __import__(package)
            print(f"[OK] {name}")
        except ImportError:
            print(f"[FAIL] {name} - Not installed")
            all_ok = False
    
    return all_ok


def check_cuda():
    """Check CUDA availability"""
    print("\nChecking CUDA/GPU support...")
    
    try:
        import torch
        
        if torch.cuda.is_available():
            print(f"[OK] CUDA available")
            print(f"   CUDA version: {torch.version.cuda}")
            print(f"   GPU count: {torch.cuda.device_count()}")
            
            for i in range(torch.cuda.device_count()):
                gpu_name = torch.cuda.get_device_name(i)
                gpu_memory = torch.cuda.get_device_properties(i).total_memory / (1024**3)
                print(f"   GPU {i}: {gpu_name} ({gpu_memory:.1f} GB)")
            
            return True
        else:
            print("[WARN] CUDA not available (CPU mode only)")
            return False
    except Exception as e:
        print(f"[FAIL] Error checking CUDA: {e}")
        return False


def check_nvml():
    """Check NVML availability"""
    print("\nChecking NVML (GPU monitoring)...")
    
    try:
        import pynvml
        pynvml.nvmlInit()
        
        driver_version = pynvml.nvmlSystemGetDriverVersion()
        if isinstance(driver_version, bytes):
            driver_version = driver_version.decode('utf-8')
        
        device_count = pynvml.nvmlDeviceGetCount()
        
        print(f"[OK] NVML initialized")
        print(f"   Driver version: {driver_version}")
        print(f"   Devices detected: {device_count}")
        
        pynvml.nvmlShutdown()
        return True
    except Exception as e:
        print(f"[WARN] NVML not available: {e}")
        print("   (GPU metrics will be limited)")
        return False


def check_project_structure():
    """Check project files exist"""
    print("\nChecking project structure...")
    
    import os
    
    required_files = [
        'main.py',
        'config.yaml',
        'requirements.txt',
        'README.md',
        'src/__init__.py',
        'src/gpu_monitor.py',
        'src/model_loader.py',
        'src/metrics_collector.py',
        'src/benchmark_runner.py',
        'src/report_generator.py'
    ]
    
    all_ok = True
    for file in required_files:
        if os.path.exists(file):
            print(f"[OK] {file}")
        else:
            print(f"[FAIL] {file} - Missing")
            all_ok = False
    
    return all_ok


def test_gpu_monitor():
    """Test GPU monitor module"""
    print("\nTesting GPU monitor module...")
    
    try:
        from src.gpu_monitor import GPUMonitor
        
        monitor = GPUMonitor()
        system_info = monitor.get_system_info()
        gpu_info = monitor.get_gpu_info()
        
        print(f"[OK] GPU Monitor initialized")
        print(f"   Platform: {system_info.get('platform', 'Unknown')}")
        print(f"   CPU cores: {system_info.get('cpu_count', 'Unknown')}")
        print(f"   Total RAM: {system_info.get('total_memory', 'Unknown')} GB")
        
        if gpu_info:
            print(f"   GPUs detected: {len(gpu_info)}")
        else:
            print("   No GPUs detected")
        
        monitor.shutdown()
        return True
    except Exception as e:
        print(f"[FAIL] GPU Monitor test failed: {e}")
        return False


def test_model_loader():
    """Test model loader"""
    print("\nTesting model loader...")
    
    try:
        from src.model_loader import ModelFactory
        
        # Test vision model loader
        vision_config = {
            'name': 'resnet18',
            'type': 'vision',
            'source': 'torchvision',
            'input_shape': [1, 3, 224, 224]
        }
        
        loader = ModelFactory.get_loader('vision')
        print(f"[OK] Vision model loader created")
        
        # Test NLP model loader
        nlp_loader = ModelFactory.get_loader('nlp')
        print(f"[OK] NLP model loader created")
        
        return True
    except Exception as e:
        print(f"[FAIL] Model loader test failed: {e}")
        return False


def test_config_loading():
    """Test configuration loading"""
    print("\nTesting configuration loading...")
    
    try:
        import yaml
        
        with open('config.yaml', 'r') as f:
            config = yaml.safe_load(f)
        
        print(f"[OK] Configuration loaded")
        print(f"   Models configured: {len(config.get('models', []))}")
        print(f"   Batch sizes: {config['benchmark'].get('batch_sizes', [])}")
        
        return True
    except Exception as e:
        print(f"[FAIL] Config loading failed: {e}")
        return False


def main():
    """Run all verification tests"""
    print("="*70)
    print("AI MODEL BENCHMARKING SUITE - INSTALLATION VERIFICATION")
    print("="*70)
    
    results = []
    
    results.append(("Python Version", check_python_version()))
    results.append(("Required Packages", check_imports()))
    results.append(("CUDA Support", check_cuda()))
    results.append(("NVML Support", check_nvml()))
    results.append(("Project Structure", check_project_structure()))
    results.append(("GPU Monitor", test_gpu_monitor()))
    results.append(("Model Loader", test_model_loader()))
    results.append(("Configuration", test_config_loading()))
    
    print("\n" + "="*70)
    print("VERIFICATION SUMMARY")
    print("="*70)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "[PASS]" if result else "[FAIL]"
        print(f"{status} - {test_name}")
    
    print(f"\nResults: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n[SUCCESS] Installation verified successfully!")
        print("\nYou can now run benchmarks:")
        print("  python main.py --list-gpus")
        print("  python main.py --quick")
    elif passed >= total - 2:
        print("\n[WARN] Installation mostly complete with minor issues")
        print("   GPU features may be limited, but CPU benchmarking should work")
        print("\nYou can try running:")
        print("  python main.py --quick")
    else:
        print("\n[FAIL] Installation has issues that need to be resolved")
        print("\nPlease check:")
        print("  1. Python version is 3.8+")
        print("  2. All packages are installed: pip install -r requirements.txt")
        print("  3. NVIDIA drivers are installed (for GPU support)")
        print("  4. All project files are present")
    
    print("="*70)


if __name__ == "__main__":
    main()
