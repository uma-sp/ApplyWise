print("ApplyWise is running")

import json

def add_application(applications, company, role):
    applications.append({"company": company, "role": role, "status": "Applied"})

def save_applications(applications):
    with open("applications.json", "w") as file:
        json.dump(applications, file)

def load_applications():
    try:
        with open("applications.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

my_applications = []
add_application(my_applications, "Infosys", "Python Developer")
print(my_applications)
add_application(my_applications, "TCS", "Backend Developer")
print(my_applications)

def show_applications(applications):
    for app in applications:
        print(app["company"], "-", app["role"], "-", app["status"])
show_applications(my_applications)

def update_status(applications, company, new_status):
    for app in applications:
        if app["company"] == company:
            app["status"] = new_status
update_status(my_applications, "TCS", "Interview")
show_applications(my_applications)

def count_rejected(applications):
    count = 0
    for app in applications:
        if app["status"] == "Rejected":
            count = count + 1
    return count

update_status(my_applications, "Infosys", "Rejected")
print("Rejected:", count_rejected(my_applications))

def count_statuses(applications):
    counts = {}
    for app in applications:
        status = app["status"]
        if status in counts:
            counts[status] = counts[status] + 1
        else:
            counts[status] = 1
    return counts

print(count_statuses(my_applications))

company = input("Company: ")
role = input("role: ")
add_application(my_applications, company, role)
show_applications(my_applications)

