# Overview

## Benin Eats - Expense Tracker

I built a command-line Expense Tracker to learn how to build real software that uses a Cloud Database instead of storing data only on one computer.

As a software engineer, I wanted to understand how modern apps save data in the cloud so the data is available anywhere, stays saved even if my laptop is lost, and can scale to many users. This project was my way to practice that: connecting Python to Google Cloud Firestore, designing collections, and building full CRUD functionality around it.

The software is called **Benin Eats**. It helps a user track daily spending in Benin City, Nigeria — for example, food from Oba Market, transport, and other daily costs. The user creates categories with a monthly budget, then adds expenses linked to those categories.

**How to use the program:**
1. Run `python main.py`
2. Choose `1` to Add Category — e.g. Food, Budget 50000
3. Choose `2` to List Categories — copy the Category ID
4. Choose `3` to Add Expense — enter the Category ID, Amount, and Description e.g. Rice at Oba Market, 12000
5. Choose `4` to List Expenses — shows all expenses with their category name
6. Choose `5` to Update Expense — change amount or description by ID
7. Choose `6` to Delete Expense — remove an expense by ID
8. Choose `7` to Exit — data stays saved in Firestore

My purpose for writing this software was to move from local storage to cloud storage, and to learn how to model related data in a NoSQL database and keep credentials secure while working with GitHub.

[Software Demo Video](https://youtu.be/qNGqSJB8gb8)

# Cloud Database

I am using **Google Cloud Firestore**, a NoSQL document database hosted by Google Cloud.

Firestore stores data as collections of documents in JSON-like format. I chose it because it is fast, it syncs in real-time, it requires no server setup, and it works well with Python through the `firebase-admin` SDK.

**Structure of the database I created:**

I created 2 related collections to represent 2 tables:

**1. categories collection**
Each document represents one spending category:
- `name` (string) — e.g. Food, Transport
- `budget` (number) — e.g. 50000

Firestore automatically generates a unique Document ID for each category. That ID is used as a key.

**2. expenses collection**
Each document represents one expense:
- `category_id` (string) — the Document ID of the category this expense belongs to. This acts like a foreign key.
- `amount` (number) — e.g. 12000
- `description` (string) — e.g. Rice at Oba Market
- `date` (string, ISO format) — when the expense was added

**Relationship:** One Category -> Many Expenses. When I list expenses, the program does a lookup: it takes the `category_id` from the expense, fetches that category document, and displays the category name. This is the same idea as a JOIN in SQL, but done in NoSQL.

# Development Environment

**Tools I used:**
- VS Code — code editor and integrated terminal
- Git and GitHub — version control and publishing code
- Firebase Console — to create the project, create the Firestore Database, and generate the service account key
- Zoom — to record the demo video
- Windows PowerShell — to run the program and git commands

**Programming Language and Libraries:**
- **Python** — main language for the whole app
- **firebase-admin** — official Google library to connect Python to Firestore, authenticate with a service account, and do Create, Read, Update, Delete operations
- **datetime** — Python standard library, used to timestamp each expense

# Useful Websites

- [Firebase Console](https://console.firebase.google.com/)
- [Firestore Documentation](https://firebase.google.com/docs/firestore)
- [Firebase Admin SDK for Python](https://firebase.google.com/docs/admin/setup)
- [GitHub Docs - Cloning a Repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)
- [Python Documentation](https://docs.python.org/3/)

# Future Work

- Add a total-spent vs budget feature that warns the user when they go over budget for a category
- Add filtering by date range and by category, and a monthly summary report
- Add user login so each user only sees their own expenses
- Build a simple web interface with Flask or a mobile interface instead of only command-line
- Add data validation and error handling for invalid Category IDs and non-numeric amounts
- Add unit tests for the CRUD functions
