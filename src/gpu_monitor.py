"""
GPU Monitoring Module
Handles GPU detection, monitoring, and energy metrics collection
"""

import time
import psutil
import platform
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, asdict

try:
    import pynvml
    NVML_AVAILABLE = True
except ImportError:
    NVML_AVAILABLE = False

try:
    import torch
    TORCH_AVAILABLE = True
except ImportError:
    TORCH_AVAILABLE = False


@dataclass
class GPUInfo:
    """GPU information dataclass"""
    index: int
    name: str
    compute_capability: Optional[Tuple[int, int]]
    total_memory: int  # in MB
    driver_version: str
    cuda_version: Optional[str]


@dataclass
class GPUMetrics:
    """GPU metrics dataclass"""
    timestamp: float
    gpu_index: int
    utilization: float  # percentage
    memory_used: int  # MB
    memory_total: int  # MB
    temperature: float  # Celsius
    power_draw: float  # Watts
    power_limit: float  # Watts


class GPUMonitor:
    """Monitor GPU performance and energy consumption"""
    
    def __init__(self):
        self.initialized = False
        self.gpu_handles = []
        
        if NVML_AVAILABLE:
            try:
                pynvml.nvmlInit()
                self.initialized = True
                device_count = pynvml.nvmlDeviceGetCount()
                self.gpu_handles = [
                    pynvml.nvmlDeviceGetHandleByIndex(i) 
                    for i in range(device_count)
                ]
            except Exception as e:
                print(f"Warning: Failed to initialize NVML: {e}")
                self.initialized = False
    
    def get_gpu_info(self) -> List[GPUInfo]:
        """Get information about all available GPUs"""
        gpus = []
        
        if self.initialized:
            for idx, handle in enumerate(self.gpu_handles):
                try:
                    name = pynvml.nvmlDeviceGetName(handle)
                    if isinstance(name, bytes):
                        name = name.decode('utf-8')
                    
                    memory_info = pynvml.nvmlDeviceGetMemoryInfo(handle)
                    driver_version = pynvml.nvmlSystemGetDriverVersion()
                    if isinstance(driver_version, bytes):
                        driver_version = driver_version.decode('utf-8')
                    
                    cuda_version = None
                    if TORCH_AVAILABLE and torch.cuda.is_available():
                        cuda_version = torch.version.cuda
                        compute_capability = torch.cuda.get_device_capability(idx)
                    else:
                        compute_capability = None
                    
                    gpus.append(GPUInfo(
                        index=idx,
                        name=name,
                        compute_capability=compute_capability,
                        total_memory=memory_info.total // (1024 * 1024),
                        driver_version=driver_version,
                        cuda_version=cuda_version
                    ))
                except Exception as e:
                    print(f"Warning: Failed to get info for GPU {idx}: {e}")
        
        elif TORCH_AVAILABLE and torch.cuda.is_available():
            # Fallback to torch-only info
            for idx in range(torch.cuda.device_count()):
                gpus.append(GPUInfo(
                    index=idx,
                    name=torch.cuda.get_device_name(idx),
                    compute_capability=torch.cuda.get_device_capability(idx),
                    total_memory=torch.cuda.get_device_properties(idx).total_memory // (1024 * 1024),
                    driver_version="Unknown",
                    cuda_version=torch.version.cuda
                ))
        
        return gpus
    
    def get_current_metrics(self, gpu_index: int = 0) -> Optional[GPUMetrics]:
        """Get current GPU metrics"""
        if not self.initialized or gpu_index >= len(self.gpu_handles):
            return None
        
        try:
            handle = self.gpu_handles[gpu_index]
            
            # Get utilization
            utilization = pynvml.nvmlDeviceGetUtilizationRates(handle)
            
            # Get memory info
            memory_info = pynvml.nvmlDeviceGetMemoryInfo(handle)
            
            # Get temperature
            try:
                temperature = pynvml.nvmlDeviceGetTemperature(
                    handle, pynvml.NVML_TEMPERATURE_GPU
                )
            except:
                temperature = 0.0
            
            # Get power draw
            try:
                power_draw = pynvml.nvmlDeviceGetPowerUsage(handle) / 1000.0  # mW to W
            except:
                power_draw = 0.0
            
            # Get power limit
            try:
                power_limit = pynvml.nvmlDeviceGetPowerManagementLimit(handle) / 1000.0
            except:
                power_limit = 0.0
            
            return GPUMetrics(
                timestamp=time.time(),
                gpu_index=gpu_index,
                utilization=utilization.gpu,
                memory_used=memory_info.used // (1024 * 1024),
                memory_total=memory_info.total // (1024 * 1024),
                temperature=temperature,
                power_draw=power_draw,
                power_limit=power_limit
            )
        except Exception as e:
            print(f"Warning: Failed to get metrics for GPU {gpu_index}: {e}")
            return None
    
    def monitor_continuous(self, gpu_index: int = 0, duration: float = 1.0, 
                          interval: float = 0.1) -> List[GPUMetrics]:
        """Monitor GPU metrics continuously for a duration"""
        metrics = []
        start_time = time.time()
        
        while time.time() - start_time < duration:
            metric = self.get_current_metrics(gpu_index)
            if metric:
                metrics.append(metric)
            time.sleep(interval)
        
        return metrics
    
    def get_system_info(self) -> Dict:
        """Get system information"""
        info = {
            "platform": platform.platform(),
            "processor": platform.processor(),
            "python_version": platform.python_version(),
            "cpu_count": psutil.cpu_count(logical=False),
            "cpu_count_logical": psutil.cpu_count(logical=True),
            "total_memory": psutil.virtual_memory().total // (1024 * 1024 * 1024),  # GB
        }
        
        if TORCH_AVAILABLE:
            info["torch_version"] = torch.__version__
            info["cuda_available"] = torch.cuda.is_available()
            if torch.cuda.is_available():
                info["cuda_version"] = torch.version.cuda
                info["cudnn_version"] = torch.backends.cudnn.version()
                info["gpu_count"] = torch.cuda.device_count()
        
        return info
    
    def shutdown(self):
        """Shutdown NVML"""
        if self.initialized:
            try:
                pynvml.nvmlShutdown()
            except:
                pass
    
    def __del__(self):
        self.shutdown()
