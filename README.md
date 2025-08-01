# 🏛️ Court Data Fetcher App

This is a simple web application that simulates fetching case details from a public court database based on inputs like **Case Type**, **Case Number**, and **Filing Year**.

---

## 🚀 What Does It Do?

- The app takes **case details** as input through a form
- Displays **parties involved, filing date, next hearing, and a dummy order PDF**
- Handles **invalid entries** with clear messages
- Logs each query to an **SQLite database** for tracking

---

## 🖥️ Technologies Used

| Component  | Details |
|------------|---------|
| Language   | Python 3.x |
| Framework | Flask (lightweight backend framework) |
| Editor     | PyCharm |
| Database   | SQLite (for logging search history) |
| UI         | HTML + Bootstrap |
| Deployment | Runs locally using Flask server |

---

## 📄 Inputs Required (What to Type in the Form)

To simulate valid case data, use the following **test inputs**:

| Field         | Value       |
|---------------|-------------|
| **Case Type** | Civil       |
| **Case Number** | 12345     |
| **Filing Year** | 2023      |

✅ These values will return dummy case data (simulated court result).

❌ Any other input will return a helpful message like:  
> ⚠️ No case found for the entered details.  
> Try: Civil, 12345, 2023

---

## 📦 How to Run Locally

### 1. Clone the repo:
```bash
git clone https://github.com/shravyaz/court-data-fetcher.git
cd court-data-fetcher
2. Create virtual environment (optional but recommended)
bash
Copy
Edit
python -m venv .venv
3. Activate the virtual environment:
Windows (PowerShell):

bash
Copy
Edit
.venv\Scripts\activate
4. Install dependencies:
bash
Copy
Edit
pip install flask
5. Run the app:
bash
Copy
Edit
python app.py
The app will be running at:
🌐 http://127.0.0.1:5000/

🧠 About the Data
This app does not currently scrape real court websites.
Instead, it uses predefined dummy data for demonstration purposes.

❓Why No Scraping?
Real court websites like Delhi High Court or District Courts often have:

ViewState tokens

Session restrictions

CAPTCHA (which needs legal workarounds or API use)

Since solving those requires more time and legal clarity, we’ve:

Simulated a successful response

Logged all user activity

Focused on backend, logic, error-handling, and logging

🗃️ Logging with SQLite
Every time a user searches a case:

Their input + result (or "No result found") is logged

Data saved in court_logs.db

Stored values: case_type, case_number, filing_year, timestamp, response

🛠 How to View Logs:
Open court_logs.db using DB Browser for SQLite

Go to the "Browse Data" tab

Select the logs table

See all search records with timestamps

✅ Features Implemented
 Simple, clean UI

 Form with dropdown + validation

 Dummy case data display

 SQLite logging

 User-friendly error messages

 Prepared for expansion (actual scraping, CAPTCHA bypass)

⚠️ Future Work / Improvements
Integrate real court site scraping with proper CAPTCHA bypass

Add admin route to view logs inside the app

Add multi-court options and PDFs from real cases

🙋‍♀️ Note for the Reviewer
This app was built in a short time frame as part of an internship task.
While real-time court scraping is not implemented, the project reflects:

Real-world Flask development

Database logging

Clear UI/UX thinking

Thoughtful fallback and input handling

Awareness of legal and technical challenges

👩‍💻 Created By
Shravya N.
Python & Web Developer
GitHub: shravyaz
