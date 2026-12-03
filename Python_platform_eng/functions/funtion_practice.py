def check_server_status(server_name, cpu, memory):
    if cpu > 80 or memory > 85:
        status = "WARNING"
    else:
        status = "HEALTHY"

    return {
        "server": server_name,
        "cpu": cpu,
        "memory": memory,
        "status": status
    }


server = check_server_status("EKS-NODE-01", 90, 70)

print(server)