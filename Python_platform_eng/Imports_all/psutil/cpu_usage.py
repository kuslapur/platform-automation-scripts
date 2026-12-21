import psutil

disk = psutil.disk_usage('/')
cpu = psutil.cpu_percent(interval=1)
