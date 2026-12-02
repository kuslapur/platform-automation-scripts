pods = ["nginx", "redis", "payment", "frontend"]

for index, pod in enumerate(pods, start=1):
    print(f"Pod {index}: {pod}")

servers = ["web01", "web02", "db01"]
ips = ["10.0.0.1", "10.0.0.2", "10.0.0.3"]

for server, ip in zip(servers, ips):
    print(f"{server} : {ip}")