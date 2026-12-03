pods = [
    {"name": "nginx-01", "status": "Running"},
    {"name": "nginx-02", "status": "Failed"},
    {"name": "redis-01", "status": "Running"},
    {"name": "mysql-01", "status": "Pending"},
    {"name": "api-01", "status": "Failed"}
]

failed_pods = [pod for pod in pods if pod["status"] == "Failed"]
print(f"Failed pods: {failed_pods}")

running_count = sum(1 for pod in pods if pod["status"] == "Running")
failed_count = sum(1 for pod in pods if pod["status"] == "Failed")

for pod in pods:
    print(pod["name"])

