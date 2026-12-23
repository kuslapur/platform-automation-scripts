
import requests
import json
from datetime import datetime

API_URL = "https://jsonplaceholder.typicode.com/users"

def validate_api():

    print("Starting API validation...")

    try:
        response = requests.get(API_URL, timeout=10)

        # Validate HTTP status
        if response.status_code != 200:
            print("API FAILED: Invalid HTTP status")
            return

        # Convert response into JSON
        data = response.json()

        # Validate response structure
        if not isinstance(data, list):
            print("API FAILED: Expected a list")
            return

        required_fields = ["id", "name", "email", "username"]

        valid_users = 0
        invalid_users = []

        for user in data:

            missing_fields = [
                field for field in required_fields
                if field not in user or not user[field]
            ]

            if missing_fields:
                invalid_users.append({
                    "user_id": user.get("id"),
                    "missing_fields": missing_fields
                })
            else:
                valid_users += 1

        report = {
            "checked_at": datetime.now().isoformat(),
            "http_status": response.status_code,
            "total_users": len(data),
            "valid_users": valid_users,
            "invalid_users": invalid_users,
            "result": "PASS" if not invalid_users else "FAIL"
        }

        with open("validation_report.json", "w") as file:
            json.dump(report, file, indent=4)

        print("\nValidation completed!")
        print("Total users:", len(data))
        print("Valid users:", valid_users)
        print("Invalid users:", len(invalid_users))
        print("Result:", report["result"])

    except requests.exceptions.RequestException as error:
        print("API connection error:", error)

    except ValueError:
        print("API returned invalid JSON")


validate_api()
