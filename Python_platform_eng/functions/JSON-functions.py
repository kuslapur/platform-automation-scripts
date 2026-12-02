import json
server = {

    "name": "MyServer",
    "cpu": "Intel Xeon",
    "ram": "32GB",
    "status": "active"
}   

with open("server.json", "w") as f:
    json.dump(server, f, indent=4)

with open("server.json", "r") as f:
    server_data = json.load(f)
    print(server_data)