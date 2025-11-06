"""
Unit tests for GPU Monitor module
"""

import sys
sys.path.append('..')

import pytest
from src.gpu_monitor import GPUMonitor, GPUInfo, GPUMetrics


def test_gpu_monitor_initialization():
    """Test GPU monitor can be initialized"""
    monitor = GPUMonitor()
    assert monitor is not None


def test_get_system_info():
    """Test system info retrieval"""
    monitor = GPUMonitor()
    info = monitor.get_system_info()
    
    assert 'platform' in info
    assert 'processor' in info
    assert 'python_version' in info
    assert 'cpu_count' in info
    assert 'total_memory' in info


def test_get_gpu_info():
    """Test GPU info retrieval"""
    monitor = GPUMonitor()
    gpu_info = monitor.get_gpu_info()
    
    # Should return a list (empty if no GPUs)
    assert isinstance(gpu_info, list)
    
    # If GPUs are present, check structure
    if gpu_info:
        gpu = gpu_info[0]
        assert isinstance(gpu, GPUInfo)
        assert hasattr(gpu, 'index')
        assert hasattr(gpu, 'name')
        assert hasattr(gpu, 'total_memory')


def test_get_current_metrics():
    """Test current GPU metrics retrieval"""
    monitor = GPUMonitor()
    
    if monitor.initialized:
        metrics = monitor.get_current_metrics(0)
        
        if metrics:
            assert isinstance(metrics, GPUMetrics)
            assert metrics.gpu_index == 0
            assert metrics.utilization >= 0
            assert metrics.memory_used >= 0
    else:
        # If NVML not available, should return None
        metrics = monitor.get_current_metrics(0)
        assert metrics is None


def test_monitor_shutdown():
    """Test monitor can be shut down cleanly"""
    monitor = GPUMonitor()
    monitor.shutdown()
    # Should not raise exception


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
