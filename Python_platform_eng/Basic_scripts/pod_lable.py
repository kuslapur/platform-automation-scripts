pod_labels = {
    "app": "billing-api",
    "tier": "backend",
    "env": "prod",
}

for key, value in pod_labels.items():
    print(f"{key}: {value}")


for key in pod_labels:
    print(f"{key}: {pod_labels[key]}")