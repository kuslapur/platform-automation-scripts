namespace = "payments"
ready_replicas = 2
desired_replicas = 3

print(namespace)
print(ready_replicas)
print(desired_replicas)


print("namespace", namespace)
print("ready_replicas", ready_replicas)
print("desired_replicas", desired_replicas)

print(f"namespace: {namespace}, ready_replicas: {ready_replicas}, desired_replicas: {desired_replicas}")

print("namespace: {}, ready_replicas: {}, desired_replicas: {}".format(namespace, ready_replicas, desired_replicas))
print("namespace", namespace, "ready_replicas", ready_replicas, "desired_replicas", desired_replicas)

print(f"{namespace=} {ready_replicas=} {desired_replicas=}")