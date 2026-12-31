# How long has this computer run since its start, and how much of it asleep? Run: python3 asleep.py
import sys, time
if sys.platform == "darwin": all_time, awake = time.CLOCK_MONOTONIC, time.CLOCK_UPTIME_RAW
else: all_time, awake = time.CLOCK_BOOTTIME, time.CLOCK_MONOTONIC
total, up = time.clock_gettime(all_time), time.clock_gettime(awake)
print(f"since the start {total / 3600:.1f} h, awake {up / 3600:.1f} h, asleep {(total - up) / 3600:.1f} h")
