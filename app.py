from flask import Flask, render_template, request, jsonify, send_file,redirect
from google import genai
import io
import zipfile
import sqlite3
import os

app = Flask(__name__)

# Gemini API Client
client = genai.Client(
    api_key="Gemini_API_KEY"
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    try:
        data = request.get_json()

        website_name = data.get("websiteName")
        website_type = data.get("websiteType")
        description = data.get("description")

        prompt = f"""
Create a modern {website_type} website.

Website Name:
{website_name}

Website Description:
{description}

Requirements:
- The website title should be "{website_name}".
- Display "{website_name}" in the hero section.
- Design the website according to the description.
- Create a professional, modern and responsive single-page website.

Return your response in EXACTLY this format.

===HTML===
(Complete HTML code only)

===CSS===
(Complete CSS code only)

===JS===
(Complete JavaScript code only)

Rules:
- Do NOT use markdown.
- Do NOT wrap the code inside ```html, ```css or ```javascript.
- HTML must include:
    <link rel="stylesheet" href="style.css">
- HTML must include:
    <script src="script.js"></script>
- Include:
    Home, About, Services, Gallery, Contact and Footer.
- Navigation should scroll to sections.
- Use attractive colors, animations, icons, modern cards and hover effects.
- Make the design fully responsive.
- Do not create multiple HTML pages.
"""

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        result = response.text

        print("====================")
        print("Website generated successfully.")
        print("====================")

        html = ""
        css = ""
        js = ""

        if "===HTML===" in result and "===CSS===" in result:
            html = result.split("===HTML===")[1].split("===CSS===")[0].strip()

        if "===CSS===" in result and "===JS===" in result:
            css = result.split("===CSS===")[1].split("===JS===")[0].strip()

        if "===JS===" in result:
            js = result.split("===JS===")[1].strip()

        # Save Website to SQLite
        conn = sqlite3.connect("website_generator.db")
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO generated_websites
        (
            website_name,
            website_type,
            prompt,
            html_code,
            js_code,
            css_code
        )
        VALUES (?, ?, ?, ?, ?,?)
        """, (
            website_name,
            website_type,
            description,
            html,
            js,
            css
        ))

        conn.commit()
        print("Website saved successfully!")
        conn.close()

        # Fix navigation links
        html = html.replace('href="about.html"', 'href="#about"')
        html = html.replace('href="services.html"', 'href="#services"')
        html = html.replace('href="gallery.html"', 'href="#gallery"')
        html = html.replace('href="contact.html"', 'href="#contact"')

        html = html.replace('href="/about"', 'href="#about"')
        html = html.replace('href="/services"', 'href="#services"')
        html = html.replace('href="/gallery"', 'href="#gallery"')
        html = html.replace('href="/contact"', 'href="#contact"')

        return jsonify({
            "html": html,
            "css": css,
            "js": js
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        })


@app.route("/download", methods=["POST"])
def download():

    try:
        data = request.get_json()

        html = data.get("html", "")
        css = data.get("css", "")
        js = data.get("js", "")

        if '<link rel="stylesheet" href="style.css">' not in html:
            html = html.replace(
                "</head>",
                '\n<link rel="stylesheet" href="style.css">\n</head>'
            )

        if '<script src="script.js"></script>' not in html:
            html = html.replace(
                "</body>",
                '\n<script src="script.js"></script>\n</body>'
            )

        zip_buffer = io.BytesIO()

        with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
            zip_file.writestr("index.html", html)
            zip_file.writestr("style.css", css)
            zip_file.writestr("script.js", js)

        zip_buffer.seek(0)

        return send_file(
            zip_buffer,
            mimetype="application/zip",
            as_attachment=True,
            download_name="AI_Website.zip"
        )

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500

@app.route("/history")
def history():
    print("DB Path:", os.path.abspath("website_generator.db"))
    conn = sqlite3.connect("website_generator.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM generated_websites
        ORDER BY id DESC
    """)

    websites = cursor.fetchall()

    conn.close()

    return render_template(
        "history.html",
        websites=websites
    )
@app.route("/delete/<int:id>")
def delete(id):

    conn = sqlite3.connect("website_generator.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM generated_websites WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/history")


@app.route("/view/<int:id>")
def view(id):

    conn = sqlite3.connect("website_generator.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM generated_websites WHERE id=?",
        (id,)
    )

    website = cursor.fetchone()

    conn.close()

    if website is None:
        return "Website not found"

    html = website["html_code"]
    css = website["css_code"]
    js = website["js_code"]

    # Embed the CSS into the HTML
    html = html.replace(
        "</head>",
        f"<style>{css}</style></head>"
    )

    return html
@app.route("/download_saved/<int:id>")
def download_saved(id):

    conn = sqlite3.connect("website_generator.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM generated_websites WHERE id=?",
        (id,)
    )

    website = cursor.fetchone()

    conn.close()

    if website is None:
        return "Website not found"

    html = website["html_code"]
    css = website["css_code"]
    js = website["js_code"]

    # Ensure HTML links to CSS and JS
    if '<link rel="stylesheet" href="style.css">' not in html:
        html = html.replace(
            "</head>",
            '\n<link rel="stylesheet" href="style.css">\n</head>'
        )

    if '<script src="script.js"></script>' not in html:
        html = html.replace(
            "</body>",
            '\n<script src="script.js"></script>\n</body>'
        )

    zip_buffer = io.BytesIO()

    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:

        zip_file.writestr("index.html", html)
        zip_file.writestr("style.css", css)
        zip_file.writestr("script.js", js)

    zip_buffer.seek(0)

    return send_file(
        zip_buffer,
        mimetype="application/zip",
        as_attachment=True,
        download_name=f"{website['website_name']}.zip"
    )
if __name__ == "__main__":
    app.run(debug=True)