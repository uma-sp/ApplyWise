import json

print("ApplyWise is running")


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

def show_applications(applications):
    for app in applications:
        print(app["company"], "-", app["role"], "-", app["status"])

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

def count_statuses(applications):
    counts = {}
    for app in applications:
        status = app["status"]
        if status in counts:
            counts[status] = counts[status] + 1
        else:
            counts[status] = 1
    return counts

my_applications = load_applications()

company = input("Company: ")
role = input("Role: ")

if company.strip() == "" or role.strip() == "":
    print("Company and role can't be empty.")
else:
    add_application(my_applications, company, role)

show_applications(my_applications)
save_applications(my_applications) 

