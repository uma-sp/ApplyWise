# ApplyWise

Live demo: https://applywise-bchr.onrender.com

ApplyWise is a command-line tool for tracking my job applications, so I can see where each one stands.

## Features

- Add a job application with a company and role
- Show all applications with their current status
- Update an application's status
- Show the rejection rate as a percentage:
- Show follow-up reminders: for applications waiting 7+ days with no reply.
- Record the date each application was added.
- Keep applications between runs by saving them to a file
- Sign up and log in, with each user seeing only their own applications
- Web version built with Flask: add, view, and update applications, plus rejection rate
- Deployed on Render with persistent storage

## How to run

Web version: run python app.py, then open http://127.0.0.1:5000 in your browser.

```bash
cd ~/ApplyWise
source venv/bin/activate
python main.py
```

Choose an option from the menu. Choose 6 to quit and save.

## Status values

Use these exact spellings, with capital letters:

- Applied
- Interview
- Rejected

## Next steps

- Make status matching case-insensitive
- Save automatically after every change
- Log in to the menu, so it shows only the logged-in user's applications
- Follow-up reminders on the web version