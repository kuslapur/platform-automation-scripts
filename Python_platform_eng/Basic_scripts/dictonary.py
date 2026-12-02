from operator import add


server = {
    "hostname": "eks-worker-01",
    "ip": "10.0.1.25",
    "cpu": 75,
    "memory": 82,
    "status": "Running"
}

# Print hostname
# Print IP address
# Update CPU to 90
# Add region: ap-south-1
# Print all key-value pairs

print("Hostname:", server["hostname"])
print("IP Address:", server["ip"])
print("CPU Usage:", server["cpu"])
print("Memory Usage:", server["memory"])
print("Status:", server["status"])

server["cpu"] = 90

print("Updated CPU Usage:", server["cpu"])

server["region"] = "ap-south-1" 
print("Region added:", server["region"])

for key, value in server.items():
    print(f"{key}: {value}")