import time
import psutil
import speedtest
import asyncio
from typing import Dict, Optional

class SpeedMonitor:
    def __init__(self):
        self.prev_io = psutil.net_io_counters()
        self.prev_time = time.time()
        self.download_speed = 0.0
        self.upload_speed = 0.0

    def update(self):
        curr_io = psutil.net_io_counters()
        curr_time = time.time()
        
        interval = curr_time - self.prev_time
        if interval <= 0:
            return

        # Calculate bytes per second
        bytes_sent = curr_io.bytes_sent - self.prev_io.bytes_sent
        bytes_recv = curr_io.bytes_recv - self.prev_io.bytes_recv
        
        self.download_speed = (bytes_recv / interval) * 8 / 1_000_000  # Mbps
        self.upload_speed = (bytes_sent / interval) * 8 / 1_000_000    # Mbps
        
        self.prev_io = curr_io
        self.prev_time = curr_time

    async def run_speed_test(self) -> Dict[str, float]:
        """Runs a full speed test using speedtest-cli."""
        loop = asyncio.get_event_loop()
        st = await loop.run_in_executor(None, speedtest.Speedtest)
        
        # Find best server
        await loop.run_in_executor(None, st.get_best_server)
        
        # Perform tests
        download = await loop.run_in_executor(None, st.download)
        upload = await loop.run_in_executor(None, st.upload)
        results = st.results.dict()
        
        return {
            "download": download / 1_000_000,  # Mbps
            "upload": upload / 1_000_000,      # Mbps
            "ping": results["ping"]            # ms
        }
