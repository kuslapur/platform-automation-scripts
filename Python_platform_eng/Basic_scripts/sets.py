from os import name


namespaces = {
    "default",
    "production",
    "development",
    "production",
    "monitoring",
    "default"
}

# Print unique namespaces
# Add staging
# Remove default
# Print namespace count

print("Unique Namespaces:", namespaces)
namespaces.add("staging")
print("Namespaces after adding staging:", namespaces)
