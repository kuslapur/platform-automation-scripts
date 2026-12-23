
import requests
import time
import json
from datetime import datetime

# API endpoints to monitor
services = {
    "JSONPlaceholder": "https://jsonplaceholder.typicode.com/posts/1",
    "HTTPBin": "https://httpbin.org/get",
    "GitHub API": "https://api.github.com"
}

health_report = []

def check_api(name, url):
    print(f"\nChecking {name}...")

    try:
        start_time = time.time()

        response = requests.get(url, timeout=10)

        end_time = time.time()

        response_time = round((end_time - start_time) * 1000, 2)

        result = {
            "service": name,
            "url": url,
            "status_code": response.status_code,
            "response_time_ms": response_time,
            "health": "UP" if response.ok else "DOWN",
            "checked_at": datetime.now().isoformat()
        }

        print(f"Status: {result['health']}")
        print(f"HTTP Code: {response.status_code}")
        print(f"Response Time: {response_time} ms")

        return result

    except requests.exceptions.Timeout:
        print("ERROR: Request timed out")
        return {
            "service": name,
            "health": "TIMEOUT"
        }

    except requests.exceptions.RequestException as error:
        print(f"ERROR: {error}")
        return {
            "service": name,
            "health": "DOWN"
        }


for service, url in services.items():
    health_report.append(check_api(service, url))

# Generate JSON report
with open("health_report.json", "w") as file:
    json.dump(health_report, file, indent=4)

print("\nHealth check completed!")
print("Report saved: health_report.json")
