from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    message = None
    if request.method == "POST":
        nama = request.form.get("nama")
        message = f"Mantap Codename! Datamu sudah mendarat di server 🚀"
    return render_template("index.html", message=message)

if __name__ == "__main__":
    # Jalankan tanpa debug
    app.run()
