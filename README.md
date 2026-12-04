# ⏳ Time Capsule – Letters to Your Future Self

## 📌 Project Overview

Time Capsule – Letters to Your Future Self is a menu-driven Python mini project that allows users to create digital messages for their future selves.

Users can write a message, give it a title, and select a future date to unlock it. The message remains locked until the selected date arrives. Once the unlock date is reached, users can open and read their messages.

The project helps users save their goals, dreams, memories, and predictions for the future.

## 🎯 Objectives

- Understand and apply Python classes and objects.
- Use lists and dictionaries to manage capsule data.
- Apply loops and conditional statements.
- Calculate dates and remaining days.
- Store and retrieve information using file handling.
- Handle invalid inputs using exception handling.
- Develop a practical menu-driven Python application.

## ✨ Features

1. **Create a Capsule:** Enter a title, message, and unlock date.
2. **View All Capsules:** Display all saved capsules with their unlock dates and status.
3. **Open a Capsule:** Read the message only when the unlock date arrives.
4. **Next Capsule to Unlock:** Display the nearest upcoming locked capsule.
5. **Save Capsules:** Automatically save capsule details in a JSON file.
6. **Load Capsules:** Retrieve previously saved capsules when the program starts.
7. **Exit:** Save the data and close the application.

## 🛠️ Technologies Used

- Python 3
- JSON
- datetime module
- File Handling
- Exception Handling

## 📚 Python Concepts Used

| Concept | Application |
|---|---|
| Class and Object | Represents each time capsule |
| List | Stores multiple capsules |
| Dictionary | Represents capsule data |
| Loops | Runs the menu and searches capsules |
| Conditional Statements | Checks capsule status |
| Date and Time | Calculates unlock dates and remaining days |
| File Handling | Saves and loads capsule information |
| Exception Handling | Handles invalid dates and missing or incorrect files |

## 📂 Project Structure

```text
Time-Capsule/
│
├── time_capsule.py
├── capsules.json
├── README.md
│
└── screenshots/
    ├── 01_menu_and_create.png
    ├── 02_view_and_locked.png
    └── 03_ready_capsule.png
```

## ▶️ How to Run the Project

**Step 1:** Install Python 3 on your computer.

**Step 2:** Download or clone this GitHub repository.

**Step 3:** Open the project folder in VS Code or any Python editor.

**Step 4:** Open the terminal and run:

```bash
python time_capsule.py
```

**Step 5:** Select an option from the displayed menu.

## 📋 Main Menu

```text
===== TIME CAPSULE =====

1. Create a capsule
2. View all capsules
3. Open a capsule
4. Next capsule to unlock
5. Exit

Enter your choice:
```

## 🧪 Testing

The following test cases are considered:

- Create a capsule with a valid future date.
- Create a capsule using today's date.
- Try entering a past date.
- Try entering an incorrect date format.
- Try creating a capsule with an empty title.
- Try creating a duplicate capsule title.
- View all capsules and check their status.
- Open a locked capsule and check the remaining days.
- Restart the program and verify that saved capsules remain available.
- Test the application when the JSON file is missing.

## 🔒 Important Note

A capsule becomes Ready on or after its unlock date. The program checks the current date whenever a capsule is opened.

The messages are stored in a JSON file without encryption. Anyone who opens the saved file can read the messages. Therefore, users should not store private or confidential information.

## 📸 Screenshots

Screenshots of the application outputs are available in the `screenshots` folder.

They demonstrate:
- Main menu and capsule creation.
- Viewing capsules and locked status.
- Opening a ready capsule.

## 👩‍💻 Author
**Khushi Mashru**
