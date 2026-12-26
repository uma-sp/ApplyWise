from flask import Flask

from storage import load_applications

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

if __name__ == "__main__":
    app.run(debug = True)
