from datetime import date
from getpass import getpass
from werkzeug.security import check_password_hash
from storage import load_applications, save_applications, add_application, update_status, count_rejected, load_users

print("ApplyWise is running")

def login():
    users = load_users()
    for _ in range(3):
        username = input("Username: ").strip()
        password = getpass("Password (hidden as you type): ")
        if username in users and check_password_hash(users[username], password):
            print("Welcome,", username)
            return username
        print("Wrong username or password.")
    return None

def show_applications(applications):
    for app in applications:
        print(app["company"], "-", app["role"], "-", app["status"])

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

current_user = login()
if current_user is None:
    print("Too many attempts. Goodbye.")
    raise SystemExit

my_applications = load_applications()

while True:
    mine = [app for app in my_applications if app.get("owner") == current_user]
    print("\n1. Add application")
    print("2. Show applications")
    print("3. Update status")
    print("4. Rejection rate")
    print("5. Follow-up reminders")
    print("6. Quit")
    choice = input("Choose: ")

    if choice == "1":
        company = input("Company: ").strip()
        role = input("Role: ").strip()
        if company == "" or role == "":
            print("Company and role can't be empty.")
        else:
            add_application(my_applications, company, role, current_user)
    elif choice == "2":
        show_applications(mine)
    elif choice == "3":
        company = input("Company to update: ").strip()
        new_status = input("New status (Applied, Interview, or Rejected): ").strip()
        if new_status not in ["Applied", "Interview", "Rejected"]:
            print("Status must be Applied, Interview, or Rejected.")
        else:
            update_status(mine, company, new_status)
    elif choice == "4":
        rejection_rate(mine)
    elif choice == "5":
        follow_up_reminders(mine)
    elif choice == "6":
        save_applications(my_applications)
        break
    else:
        print("Please choose 1 to 6.")