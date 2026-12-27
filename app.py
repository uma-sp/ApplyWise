from flask import Flask, request, redirect
from storage import load_applications, save_applications, add_application, update_status, count_rejected

app = Flask(__name__)

STYLE = """
<style>
  body {
    background: #F5EFE0;
    font-family: Georgia, serif;
    color: #1E4D2B;
    margin: 0;
  }
  header {
    background: #1E4D2B;
    color: #F5EFE0;
    padding: 24px 32px;
  }
  header h1 { margin: 0; font-size: 28px; }
  main { padding: 32px; }
  a { color: #1E4D2B; }
  .nav { display: flex; gap: 20px; flex-wrap: wrap; }
  .card {
    background: #FFFDF6;
    border: 2px solid #1E4D2B;
    border-radius: 12px;
    padding: 24px;
    min-width: 200px;
    text-align: center;
    font-size: 18px;
    text-decoration: none;
    color: #1E4D2B;
  }
  .card:hover { background: #E4EDD8; }
</style>
"""

def page(title, body):
    return f"""<!DOCTYPE html>
<html>
<head>
  <title>{title}</title>
  {STYLE}
</head>
<body>
  <header><h1>ApplyWise</h1></header>
  <main>
    {body}
  </main>
</body>
</html>"""

@app.route("/")
def home():
    body = '''
    <h2>Welcome to the ApplyWise job tracker</h2>
    <div class="nav">
      <a class="card" href="/applications">View applications</a>
      <a class="card" href="/applications/new">Add application</a>
      <a class="card" href="/applications/update">Update status</a>
    </div>
    '''
    return page("Home", body)

@app.route("/applications")
def show_applications_page():
    applications = load_applications()
    lines = ["<h1>My Applications</h1>", "<ul>"]
    for item in applications:
        lines.append("<li>" + item["company"] + " - " + item["role"] + " - " + item["status"] + "</li>")
    lines.append("</ul>")
    total = len(applications)
    if total > 0:
        rejected = count_rejected(applications)
        rate = rejected/total * 100
        lines.append("<p>Rejection rate: " + str(round(rate, 1)) + "%</p>")
    return "\n".join(lines)

@app.route("/applications/new", methods=["GET", "POST"])
def new_application():
    if request.method == "POST":
        company = request.form["company"].strip()
        role = request.form["role"].strip()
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

@app.route("/applications/update", methods=["GET", "POST"])
def update_application():
    if request.method == "POST":
        company = request.form["company"]
        new_status = request.form["status"]
        if company.strip() != "":
            applications = load_applications()
            update_status(applications, company, new_status)
            save_applications(applications)
        return redirect("/applications")
    return '''
    <h1>Update status</h1>
    <form method="post">
        Company: <input name="company">
        Status: <select name="status">
            <option>Applied</option>
            <option>Interview</option>
            <option>Rejected</option>
        </select>
        <button type="submit">Update</button>
    </form>
    '''

if __name__ == "__main__":
    app.run(debug = True)
