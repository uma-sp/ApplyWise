import json

from datetime import date

print("ApplyWise is running")


def add_application(applications, company, role):
    applications.append({"company": company, "role": role, "status": "Applied", "date": date.today().isoformat()})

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

def rejection_rate(applications):
    total = len(applications)
    if total == 0:
        print("No applications yet.")
        return
    rejected = count_rejected(applications)
    rate = rejected / total * 100
    print("Rejected:", rejected, "of", total, "-", round(rate, 1), "%")

def follow_up_reminders(applications):
    print("Applications waiting 7+ days with no reply:")
    found = False
    for app in applications:
        if app["status"] == "Applied" and "date" in app:
            days_waiting = (date.today() - date.fromisoformat(app["date"])).days
            if days_waiting >= 7:
                print(app["company"], "-", app["role"], "-", days_waiting, "days")
                found = True
    if not found:
        print("No follow-ups due.")


my_applications = load_applications()

while True:
    print("\n1. Add application")
    print("2. Show applications")
    print("3. Update status")
    print("4. Rejection rate")
    print("5. Follow-up reminders")
    print("6. Quit")
    choice = input("Choose: ")

    if choice == "1":
        company = input("Company: ")
        role = input("Role: ")
        if company.strip() == "" or role.strip() == "":
            print("Company and role can't be empty.")
        else:
            add_application(my_applications, company, role)
    elif choice == "2":
        show_applications(my_applications)
    elif choice == "3":
        company = input("Company to update: ")
        new_status = input("New status: ")
        update_status(my_applications, company, new_status)
    elif choice == "4":
        rejection_rate(my_applications)
    elif choice == "5":
        follow_up_reminders(my_applications)
    elif choice == "6":
        save_applications(my_applications)
        break 
    else:
        print("Please choose 1 to 5.")

