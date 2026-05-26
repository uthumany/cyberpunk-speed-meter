import pytest
from speed_meter import SpeedMonitor

def test_monitor_initialization():
    monitor = SpeedMonitor()
    assert monitor.download_speed == 0.0
    assert monitor.upload_speed == 0.0

def test_monitor_update():
    monitor = SpeedMonitor()
    monitor.update()
    # After update, speeds should be calculated (even if 0)
    assert isinstance(monitor.download_speed, float)
    assert isinstance(monitor.upload_speed, float)
