"""
Unit tests for Metrics Collector module
"""

import sys
sys.path.append('..')

import pytest
import time
from src.metrics_collector import MetricsCollector, BenchmarkMetrics


def test_metrics_collector_initialization():
    """Test metrics collector initialization"""
    collector = MetricsCollector("test_model", "cuda", 1, "fp32")
    
    assert collector.model_name == "test_model"
    assert collector.device == "cuda"
    assert collector.batch_size == 1
    assert collector.precision == "fp32"
    assert len(collector.latencies) == 0


def test_record_latency():
    """Test latency recording"""
    collector = MetricsCollector("test_model", "cuda", 1, "fp32")
    
    collector.record_latency(10.5)
    collector.record_latency(11.2)
    collector.record_latency(9.8)
    
    assert len(collector.latencies) == 3
    assert collector.latencies[0] == 10.5


def test_record_gpu_metrics():
    """Test GPU metrics recording"""
    collector = MetricsCollector("test_model", "cuda", 1, "fp32")
    
    metrics = {
        'utilization': 85.5,
        'temperature': 72.0,
        'power_draw': 150.5
    }
    
    collector.record_gpu_metrics(metrics)
    assert len(collector.gpu_metrics) == 1


def test_record_memory():
    """Test memory recording"""
    collector = MetricsCollector("test_model", "cuda", 1, "fp32")
    
    collector.record_memory(1024.0, 2048.0, 1500.0)
    assert len(collector.memory_snapshots) == 1


def test_compute_metrics():
    """Test metrics computation"""
    collector = MetricsCollector("test_model", "cuda", 8, "fp32")
    
    # Add sample latencies
    latencies = [10.0, 11.0, 9.5, 10.5, 12.0, 9.8, 11.2, 10.3]
    for lat in latencies:
        collector.record_latency(lat)
    
    # Add timing
    collector.start_time = time.time()
    time.sleep(0.01)  # Small delay
    collector.end_time = time.time()
    
    # Compute metrics
    metrics = collector.compute_metrics()
    
    assert isinstance(metrics, BenchmarkMetrics)
    assert metrics.model_name == "test_model"
    assert metrics.batch_size == 8
    assert metrics.num_iterations == len(latencies)
    assert metrics.latency_mean > 0
    assert metrics.latency_median > 0
    assert metrics.throughput > 0


def test_compute_metrics_with_gpu_data():
    """Test metrics computation with GPU data"""
    collector = MetricsCollector("test_model", "cuda", 1, "fp32")
    
    # Add latencies
    for i in range(10):
        collector.record_latency(10.0 + i * 0.5)
    
    # Add GPU metrics
    for i in range(10):
        collector.record_gpu_metrics({
            'utilization': 80.0 + i,
            'temperature': 70.0 + i,
            'power_draw': 150.0 + i * 2
        })
    
    # Add memory snapshots
    for i in range(10):
        collector.record_memory(1000.0 + i * 10, 2000.0, 1500.0 + i * 5)
    
    collector.start_time = time.time()
    time.sleep(0.01)
    collector.end_time = time.time()
    
    metrics = collector.compute_metrics()
    
    assert metrics.gpu_utilization_mean > 0
    assert metrics.power_draw_mean > 0
    assert metrics.memory_allocated > 0
    assert metrics.energy_consumed > 0


def test_metrics_to_dict():
    """Test conversion to dictionary"""
    collector = MetricsCollector("test_model", "cuda", 1, "fp32")
    
    for i in range(5):
        collector.record_latency(10.0)
    
    collector.start_time = time.time()
    collector.end_time = time.time() + 0.05
    
    metrics = collector.compute_metrics()
    metrics_dict = metrics.to_dict()
    
    assert isinstance(metrics_dict, dict)
    assert 'model_name' in metrics_dict
    assert 'latency_mean' in metrics_dict
    assert 'throughput' in metrics_dict


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
