from flask import Flask, request, redirect
from storage import load_applications, save_applications, add_application

app = Flask(__name__)

@app.route("/")
def home():
    return " ApplyWise web is running"

@app.route("/applications")
def show_applications_page():
    applications = load_applications()
    lines = ["<h1>My Applications</h1>", "<ul>"]
    for item in applications:
        lines.append("<li>" + item["company"] + " - " + item["role"] + " - " + item["status"] + "</li>")
    lines.append("</ul>")
    return "\n".join(lines)

@app.route("/applications/new", methods=["GET", "POST"])
def new_application():
    if request.method == "POST":
        company = request.form["company"]
        role = request.form["role"]
        if company.strip() != "" and role.strip() != "":
            applications = load_applications()
            add_application(applications, company, role)
            save_applications(applications)
        return redirect("/applications")
    return '''
    <h1>Add application</h1>
    <form method="post">
        Company: <input name="company">
        Role: <input name="role">
        <button type="submit">Save</button>
    </form>
    '''

if __name__ == "__main__":
    app.run(debug = True)
