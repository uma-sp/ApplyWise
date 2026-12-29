from flask import Flask, request, redirect
from urllib.parse import quote 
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
  table { border-collapse: collapse; width: 100%; background: #FFFDF6; }
  th, td { border: 1px solid #1E4D2B; padding: 10px; text-align: left; }
  th { background: #E4EDD8; }
  input, select { padding: 8px; border: 1px solid #1E4D2B; border-radius: 6px; font-size: 16px; }
  button { background: #1E4D2B; color: #F5EFE0; border: none; border-radius: 8px; padding: 10px 20px; font-size: 16px; cursor: pointer; }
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
    rows = ""
    for item in applications:
        rows += f'<tr><td>{item["company"]}</td><td>{item["role"]}</td><td>{item["status"]}</td><td>{item.get("date", "-")}</td><td><a href="/applications/update?company={quote(item["company"])}">Edit</a></td></tr>'
    body = '''
    <h2>My applications</h2>
    <div class="nav">
      <a class="card" href="/applications/new">Add application</a>
      <a class="card" href="/applications/update">Update status</a>
    </div>
    <br>
    <table>
      <tr><th>Company</th><th>Role</th><th>Status</th><th>Date</th><th>Edit</th></tr>
    '''
    body += rows
    body += "</table>"
    total = len(applications)
    if total > 0:
        rejected = count_rejected(applications)
        rate = rejected / total * 100
        body += "<p>Rejection rate: " + str(round(rate, 1)) + "%</p>"
    body += '<p><a href="/">Back to home</a></p>'
    return page("Applications", body)

@app.route("/applications/new", methods=["GET", "POST"])
def new_application():
    if request.method == "POST":
        company = request.form["company"].strip()
        role = request.form["role"].strip()
        if company != "" and role != "":
            applications = load_applications()
            add_application(applications, company, role)
            save_applications(applications)
        return redirect("/applications")
    body = '''
    <h2>Add application</h2>
    <form method="post">
      <p>Company: <input name="company"></p>
      <p>Role: <input name="role"></p>
      <button type="submit">Save</button>
    </form>
    <p><a href="/">Back to home</a></p>
    '''
    return page("Add application", body)

@app.route("/applications/update", methods=["GET", "POST"])
def update_application():
    if request.method == "POST":
        company = request.form["company"].strip()
        new_status = request.form["status"]
        if company != "":
            applications = load_applications()
            update_status(applications, company, new_status)
            save_applications(applications)
        return redirect("/applications")
    prefill = request.args.get("company", "")
    body = f'''
    <h2>Update status</h2>
    <form method="post">
      <p>Company: <input name="company" value="{prefill}"></p>
      <p>Status:
        <select name="status">
          <option>Applied</option>
          <option>Interview</option>
          <option>Rejected</option>
        </select>
      </p>
      <button type="submit">Update</button>
    </form>
    <p><a href="/">Back to home</a></p>
    '''
    return page("Update status", body)

if __name__ == "__main__":
    app.run(debug = True)
