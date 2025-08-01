import sqlite3
from datetime import datetime


from flask import Flask, render_template, request

app = Flask(__name__)

# Dummy data
dummy_cases = {
    ("Civil", "12345", "2023"): {
        "petitioner": "John Doe",
        "respondent": "Jane Smith",
        "filing_date": "01-Jan-2023",
        "next_hearing": "10-Aug-2025",
        "latest_order": "https://example.com/order.pdf"
    }
}

def log_query(case_type, case_number, filing_year, result):
    conn = sqlite3.connect('court_logs.db')
    c = conn.cursor()

    # Create table if it doesn't exist
    c.execute('''CREATE TABLE IF NOT EXISTS logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    case_type TEXT,
                    case_number TEXT,
                    filing_year TEXT,
                    response TEXT
                )''')

    # Insert log
    c.execute("INSERT INTO logs (timestamp, case_type, case_number, filing_year, response) VALUES (?, ?, ?, ?, ?)",
              (datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
               case_type,
               case_number,
               filing_year,
               str(result)))

    conn.commit()
    conn.close()


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None

    if request.method == 'POST':
        case_type = request.form['case_type']
        case_number = request.form['case_number']
        filing_year = request.form['filing_year']

        key = (case_type, case_number, filing_year)
        result = dummy_cases.get(key)

        if not result:
            error = ("⚠️ No case found for the entered details. <br>"
                     "Try using:<br>"
                     "- Case Type: <b>Civil</b><br>"
                     "- Case Number: <b>12345</b><br>"
                     "- Filing Year: <b>2023</b>")
        log_query(case_type, case_number, filing_year, result if result else "No result found")

    return render_template('index.html', result=result, error=error)


if __name__ == '__main__':
    app.run(debug=True)
