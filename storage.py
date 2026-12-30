import json
import os
from datetime import date

DATA_DIR = os.environ.get("DATA_DIR", ".")
APPLICATIONS_FILE = os.path.join(DATA_DIR, "applications.json")
USERS_FILE = os.path.join(DATA_DIR, "users.json")

def save_applications(applications):
    with open(APPLICATIONS_FILE, "w") as file:
        json.dump(applications, file)

def load_applications():
    try:
        with open(APPLICATIONS_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def update_status(applications, company, new_status):
    for app in applications:
        if app["company"] == company:
            app["status"] = new_status

def load_users():
    try:
        with open(USERS_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

def save_users(users):
    with open(USERS_FILE, "w") as file:
        json.dump(users, file)

def count_rejected(applications):
    count = 0
    for app in applications:
        if app["status"] == "Rejected":
            count = count + 1
    return count

def add_application(applications, company, role, owner=""):
    applications.append({"company": company, "role": role, "status": "Applied", "date": date.today().isoformat(), "owner": owner})

def assign_owner(applications, owner):
    for app in applications:
        if not app.get("owner"):
            app["owner"] = owner