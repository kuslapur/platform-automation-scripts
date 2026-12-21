import psutil

#cpu usage

cpu_utilisation = psutil.cpu_percent(interval=1)

#disk usage

disk_usage = psutil.disk_usage('/')

#memory usage

memory = psutil.virtual_memory()


print("CPU Utilization: {}%".format(cpu_utilisation))
print("Disk Usage: {} GiB".format(disk_usage.total / (2**30)))
print("Memory Usage: {}%".format(memory.percent))

if cpu_utilisation > 80:
    print("Warning: CPU utilization is above 80%")
else:
    print("CPU utilization is within normal range.")

if memory.percent > 80:
    print("Warning: Memory usage is above 80%")
else:
    print("Memory usage is within normal range.")   

