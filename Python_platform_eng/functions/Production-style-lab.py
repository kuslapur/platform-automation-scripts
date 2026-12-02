import json

servers = [
    {"name": "web01", "cpu": 85, "memory": 70, "status": "Running"},
    {"name": "web02", "cpu": 45, "memory": 60, "status": "Running"},
    {"name": "app01", "cpu": 95, "memory": 90, "status": "Running"},
    {"name": "db01", "cpu": 30, "memory": 40, "status": "Stopped"},
    {"name": "api01", "cpu": 75, "memory": 88, "status": "Running"}
]

# Function using **kwargs
def display_server_details(**kwargs):
    print(
        f"Name: {kwargs['name']}, "
        f"CPU: {kwargs['cpu']}%, "
        f"Memory: {kwargs['memory']}%, "
        f"Status: {kwargs['status']}"
    )

try:
    # 1. Count total servers
    total_servers = len(servers)
    print(f"Total servers: {total_servers}")

    # 2. Display server names using enumerate()
    print("\nServer Names:")
    for number, server in enumerate(servers, start=1):
        print(f"{number}. {server['name']}")

    # 3. Find high-CPU servers using filter()
    high_cpu_servers = list(filter(lambda server: server["cpu"] > 80, servers))

    print("\nServers with CPU above 80%:")
    for server in high_cpu_servers:
        print(server["name"], "-", server["cpu"], "%")

    # 4. Calculate average CPU using map() and sum()
    cpu_values = list(map(lambda server: server["cpu"], servers))
    average_cpu = sum(cpu_values) / total_servers
    print(f"\nAverage CPU usage: {average_cpu:.2f}%")

    # 5. Find stopped servers
    stopped_servers = list(filter(
        lambda server: server["status"] == "Stopped",
        servers
    ))

    print("\nStopped Servers:")
    for server in stopped_servers:
        print(server["name"])

    # 6. Sort servers by CPU usage
    sorted_servers = sorted(servers, key=lambda server: server["cpu"], reverse=True)

    print("\nServers sorted by CPU usage:")
    for server in sorted_servers:
        print(server["name"], "-", server["cpu"], "%")

    # 7. Display details using **kwargs
    print("\nServer Details:")
    for server in servers:
        display_server_details(**server)

    # 8. Create and save JSON report
    report = {
        "total_servers": total_servers,
        "average_cpu": round(average_cpu, 2),
        "high_cpu_servers": high_cpu_servers,
        "stopped_servers": stopped_servers,
        "servers_sorted_by_cpu": sorted_servers
    }

    with open("infrastructure_report.json", "w") as file:
        json.dump(report, file, indent=4)

    # 10. Final health report
    print("\n--- Infrastructure Health Report ---")

    if stopped_servers:
        print("Warning: Some servers are stopped.")

    if high_cpu_servers:
        print("Warning: Some servers have high CPU usage.")

    if not stopped_servers and not high_cpu_servers:
        print("All infrastructure is healthy.")

    print("Report saved to infrastructure_report.json")

# 9. Handle invalid inputs/errors
except (ValueError, TypeError, KeyError) as error:
    print("Invalid server data:", error)

except FileNotFoundError:
    print("Could not create the report file.")

finally:
    print("\nInfrastructure health check completed.")