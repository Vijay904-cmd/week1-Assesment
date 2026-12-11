import csv
import json
import os
import requests
from dotenv import load_dotenv

# 1. Load API_KEY from .env
load_dotenv()
api_key = os.getenv("API_KEY")
if not api_key:
    raise RuntimeError("API_KEY not found in .env")

# 2. Read data/employees.csv with csv.DictReader
employees = []
with open("data/employees.csv", mode="r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
        employees.append(row)

# Filter high earners (salary > 50,000)
high_earners = [emp for emp in employees if emp["salary"] > 50000]

# Write data/employees.json
with open("data/employees.json", mode="w", encoding="utf-8") as jf:
    json.dump(employees, jf, indent=2)

# Write data/high_earners.csv
with open("data/high_earners.csv", mode="w", newline="", encoding="utf-8") as hf:
    fieldnames = ["id", "name", "department", "salary", "city"]
    writer = csv.DictWriter(hf, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(high_earners)

print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")

# 3. GET /users with timeout=5 and parse nested JSON fields with .get()
base_url = "https://jsonplaceholder.typicode.com"
headers = {"X-API-Key": api_key}

try:
    response = requests.get(f"{base_url}/users", headers=headers, timeout=5)
    response.raise_for_status()
    users_data = response.json()

    # Print id, name, and email of the first 3 users
    for user in users_data[:3]:
        print(f"{user.get('id')} {user.get('name')} {user.get('email')}")

    # Parse nested JSON fields safely using .get() and save to data/users.json
    parsed_users = []
    for user in users_data:
        parsed_users.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": user.get("address", {}).get("city"),
            "company_name": user.get("company", {}).get("name"),
        })

    with open("data/users.json", mode="w", encoding="utf-8") as uf:
        json.dump(parsed_users, uf, indent=2)

except requests.exceptions.Timeout:
    print("Error: Request timed out.")
except requests.exceptions.ConnectionError:
    print("Error: Network connection failed.")
except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")

# 4. Handle 404 on /users/9999 (along with Timeout and ConnectionError)
try:
    res_404 = requests.get(f"{base_url}/users/9999", headers=headers, timeout=5)
    if res_404.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        res_404.raise_for_status()
except requests.exceptions.Timeout:
    print("Error: /users/9999 timed out.")
except requests.exceptions.ConnectionError:
    print("Error: Connection failed on /users/9999.")