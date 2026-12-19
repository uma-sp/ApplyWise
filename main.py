print("ApplyWise is running")

def add_application(applications, company, role):
    applications.append({"company": company, "role": role, "status": "Applied"})

my_applications = []
add_application(my_applications, "Infosys", "Python Developer")
print(my_applications)
add_application(my_applications, "TCS", "Backend Developer")
print(my_applications)