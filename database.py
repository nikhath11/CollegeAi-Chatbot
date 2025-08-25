import sqlite3

# Connect or create database
conn = sqlite3.connect('chatbot.db')
c = conn.cursor()

# Create table for FAQs
c.execute('''
CREATE TABLE IF NOT EXISTS responses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT NOT NULL,
    answer TEXT NOT NULL
)
''')

# Insert sample FAQ data
faq_data = [
    ("admission", "Admissions start in June. Apply online at www.college.com/admissions."),
    ("library", "The library is open from 8 AM to 8 PM on weekdays."),
    ("transport", "College buses run on multiple routes covering most parts of the city.")
]

c.executemany("INSERT INTO responses (question, answer) VALUES (?, ?)", faq_data)

conn.commit()
conn.close()
print("Database created with sample FAQs!")
