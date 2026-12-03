servers = {
    "server1": "10.0.0.1",
    "server2": "10.0.0.2"
}

try:
    print(servers["server1"])
except KeyError as e:
    print(f"KeyError: {e}. The server key does not exist in the servers dictionary.")   

finally:
    print("Execution completed.")

