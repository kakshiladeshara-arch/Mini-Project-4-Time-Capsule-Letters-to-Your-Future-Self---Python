# Time Capsule – Letters to Your Future Self

A menu-driven Python mini project that lets a user save a message with a future unlock date. A capsule stays locked until its unlock date, including after the program is closed and reopened.

## Features
- Create a capsule with a title, message and unlock date (`DD-MM-YYYY`).
- Reject empty titles, duplicate titles, empty messages, invalid date formats and past dates.
- View all capsule titles, unlock dates and their `Locked` / `Ready` status.
- Open a capsule only on or after its unlock date. A locked capsule displays only the number of days remaining.
- Find the next locked capsule to unlock.
- Save and load capsules using a JSON file.
- Handle a missing or invalid save file.

## Requirements
- Python 3.8 or later
- No external packages are required.

## Run
Open a terminal in this project folder and run:

```bash
python main.py
```

The program creates `data/capsules.json` automatically when the first capsule is saved.

## Project structure

```text
time_capsule/
├── main.py
├── capsule_utils.py
├── data/
│   ├── capsules.json
│   └── sample_capsules.json
├── screenshots/
│   ├── menu.png
│   ├── locked_capsule.png
│   └── ready_capsule.png
├── tests/
│   └── test_capsule_utils.py
├── EXPECTED_OUTPUT.txt
├── TESTING_NOTES.txt
└── README.md
```

## Important note about privacy
The lock is enforced by the program's menu options. The JSON save file contains the messages in readable form, so anyone who opens that file can read them. Do not store passwords, private information or sensitive messages.

## Test with sample data
To try the included sample capsules, copy `data/sample_capsules.json` to `data/capsules.json`, then run the program. The sample file contains illustrative messages and dates. The program always compares unlock dates with the computer's current date.
