servers = [
    {"name": "web01", "cpu": 45},
    {"name": "web02", "cpu": 92},
    {"name": "app01", "cpu": 75},
    {"name": "db01", "cpu": 95}
]

with open("server_cpu_report.txt", "w") as file:
    for server in servers:
        if server["cpu"] > 90:
            file.write(f"Server {server['name']} has high CPU usage: {server['cpu']}%\n") 

print("Report generated successfully")

print(servers)
print(servers[0]["name"])
print(servers[0]["cpu"])
print(servers[1]["cpu"])