import psutil

disk = psutil.disk_usage("/")

print("Total Disk:", disk.total)
print("Used Disk:", disk.used)
print("Free Disk:", disk.free)
print("Disk Usage:", disk.percent, "%")

print(disk)