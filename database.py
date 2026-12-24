import sqlite3

conn = sqlite3.connect("website_generator.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS generated_websites(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    website_name TEXT,

    website_type TEXT,

    prompt TEXT,

    html_code TEXT,

    js_code TEXT,

    css_code TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)
""")

conn.commit()

conn.close()

print("Database Created Successfully!")