import shutil

disk = shutil.disk_usage('/')

print("Total: %d GiB" % (disk.total / (2**30)))
print("dis", disk.total)