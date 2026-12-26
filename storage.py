from datetime import date
import json

def save_applications(applications):
    with open("applications.json", "w") as file:
        json.dump(applications, file)

def load_applications():
    try:
        with open("applications.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def update_status(applications, company, new_status):
    for app in applications:
        if app["company"] == company:
            app["status"] = new_status

def count_rejected(applications):
    count = 0
    for app in applications:
        if app["status"] == "Rejected":
            count = count + 1
    return count

def add_application(applications, company, role):
    applications.append({"company": company, "role": role, "status": "Applied", "date": date.today().isoformat()})