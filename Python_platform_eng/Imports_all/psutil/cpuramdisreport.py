
import os
import json
import shutil
import psutil
import platform
import socket
from datetime import datetime

# 1. Server information
hostname = socket.gethostname()
os_name = platform.system()
username = os.getenv("USER", "unknown")

# 2. CPU information
cpu_usage = psutil.cpu_percent(interval=1)

# 3. Memory information
memory = psutil.virtual_memory()

# 4. Disk information using shutil
disk = shutil.disk_usage("/")

disk_usage = (disk.used / disk.total) * 100

# 5. Process information
process_count = len(psutil.pids())

# 6. Health status
if cpu_usage > 80 or memory.percent > 80 or disk_usage > 80:
    status = "WARNING"
else:
    status = "HEALTHY"

# 7. Create report
report = {
    "hostname": hostname,
    "operating_system": os_name,
    "username": username,
    "timestamp": datetime.now().isoformat(),
    "cpu_usage_percent": cpu_usage,
    "memory_usage_percent": memory.percent,
    "memory_available_gb": round(
        memory.available / (1024 ** 3), 2
    ),
    "disk_usage_percent": round(disk_usage, 2),
    "disk_free_gb": round(
        disk.free / (1024 ** 3), 2
    ),
    "running_processes": process_count,
    "server_status": status
}

# 8. Display report
print("\n===== SERVER HEALTH REPORT =====")

for key, value in report.items():
    print(f"{key}: {value}")

# 9. Save report as JSON
with open("server_health_report.json", "w") as file:
    json.dump(report, file, indent=4)

print("\nReport generated successfully!")
