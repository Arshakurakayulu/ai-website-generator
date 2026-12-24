from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()

    website_type = data["websiteType"]
    theme = data["theme"]
    description = data["description"]

    return jsonify({
        "title": website_type,
        "content": f"Theme: {theme}\nDescription: {description}"
    })

if __name__ == "__main__":
    app.run(debug=True)