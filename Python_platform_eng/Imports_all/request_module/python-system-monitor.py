
import psutil
import platform
import socket
import shutil
import json
from datetime import datetime

def get_system_health():

    cpu = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory()

    disk = shutil.disk_usage("/")

    hostname = socket.gethostname()

    ip_address = socket.gethostbyname(hostname)

    health = "HEALTHY"

    if cpu > 80 or memory.percent > 85:
        health = "WARNING"

    if cpu > 95 or memory.percent > 95:
        health = "CRITICAL"

    report = {
        "timestamp": datetime.now().isoformat(),
        "hostname": hostname,
        "ip_address": ip_address,
        "operating_system": platform.system(),
        "cpu_usage": cpu,
        "memory_usage": memory.percent,
        "disk_usage": round((disk.used / disk.total) * 100, 2),
        "health_status": health
    }

    return report


def main():

    result = get_system_health()

    print(json.dumps(result, indent=4))

    with open("health_report.json", "w") as file:
        json.dump(result, file, indent=4)

    print("\nSystem health report generated successfully!")


if __name__ == "__main__":
    main()
