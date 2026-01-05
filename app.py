from flask import Flask, render_template, request

app = Flask(__name__)

# Sample table data
tasks = [
    {"Task": "Clean", "Status": "Pending"},
    {"Task": "Inspect", "Status": "Completed"},
    {"Task": "Report", "Status": "In Progress"}
]

@app.route("/", methods=["GET", "POST"])
def home():
    name = None
    if request.method == "POST":
        name = request.form.get("name")
    return render_template("index.html", name=name, tasks=tasks)

if __name__ == "__main__":
    # Use port provided by Render
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
