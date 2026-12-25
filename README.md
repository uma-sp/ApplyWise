# ApplyWise

ApplyWise is a command-line tool for tracking my job applications, so I can see where each one stands.

## Features

- Add a job application with a company and role
- Show all applications with their current status
- Update an application's status
- Count how many applications were rejected
- Keep applications between runs by saving them to a file

## How to run

```bash
cd ~/ApplyWise
source venv/bin/activate
python main.py
```

Choose an option from the menu. Choose 5 to quit and save.

## Status values

Use these exact spellings, with capital letters:

- Applied
- Interview
- Rejected

## Next steps

- Make status matching case-insensitive
- Save automatically after every change