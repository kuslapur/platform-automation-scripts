def calculate_total(*args):
    return sum(args)
print(calculate_total(1, 2, 3, 4, 5))
print(calculate_total(10, 20, 30))


def server_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

server_details(hostname="localhost", port=8080, protocol="http")