import psutil
import platform
import socket
import json
import shutil
from datetime import datetime

# Threshold values
CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 80


def get_server_details():

    return {
        "hostname": socket.gethostname(),
        "ip_address": socket.gethostbyname(socket.gethostname()),
        "os_info": platform.system() + " " + platform.release(),
        "python_version": platform.python_version()
    }


def get_cpu_details():

    return {
        "cpu_usage": psutil.cpu_percent(interval=1),
        "cpu_count": psutil.cpu_count(logical=True)
    }


def get_memory_details():

    memory = psutil.virtual_memory()

    return {
        "total_memory": memory.total,
        "available_memory": memory.available,
        "memory_usage": memory.percent
    }


def get_disk_details():

    disk_usage = shutil.disk_usage("/")

    return {
        "total_disk": disk_usage.total,
        "used_disk": disk_usage.used,
        "free_disk": disk_usage.free,
        "disk_usage": (disk_usage.used / disk_usage.total) * 100
    }


def health_check(cpu_usage, memory_usage, disk_usage):

    alerts = []

    if cpu_usage > CPU_THRESHOLD:
        alerts.append("CPU usage is above threshold")

    if memory_usage > MEMORY_THRESHOLD:
        alerts.append("Memory usage is above threshold")

    if disk_usage > DISK_THRESHOLD:
        alerts.append("Disk usage is above threshold")

    return {
        "status": "WARNING" if alerts else "HEALTHY",
        "alerts": alerts
    }


def generate_report():

    server = get_server_details()
    cpu = get_cpu_details()
    memory = get_memory_details()
    disk = get_disk_details()

    health = health_check(
        cpu["cpu_usage"],
        memory["memory_usage"],
        disk["disk_usage"]
    )

    report = {
        "server": server,
        "cpu": cpu,
        "memory": memory,
        "disk": disk,
        "health": health
    }

    filename = f"server_health_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    with open(filename, "w") as report_file:
        json.dump(report, report_file, indent=4)

    print("\n===== SERVER HEALTH REPORT =====")

    print("Hostname:", server["hostname"])
    print("CPU Usage:", cpu["cpu_usage"], "%")
    print("Memory Usage:", memory["memory_usage"], "%")
    print("Disk Usage:", disk["disk_usage"], "%")
    print("Overall Status:", health["status"])

    if health["alerts"]:
        for alert in health["alerts"]:
            print("ALERT:", alert)
    else:
        print("No alerts detected.")

    print("\nJSON report generated successfully:", filename)


if __name__ == "__main__":
    generate_report()