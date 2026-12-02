pods = [
    "nginx-abc123",
    "payment-api-xyz456",
    "frontend-def789",
    "redis-ghi123"
]

print("List of Pods:", pods)

print("First pod:", pods[0])

pods.append("database-jkl456")
print("Updated list of Pods:", pods)


pods.remove("redis-ghi123")
print("List of Pods after removal:", pods)

print("Total number of Pods:", len(pods))

