import psutil

print("CPU Usage: {}%".format(psutil.cpu_percent(interval=1)))
print("CPU Count: {}".format(psutil.cpu_count(logical=True)))
print("CPU Count (Physical): {}".format(psutil.cpu_count(logical=False)))   