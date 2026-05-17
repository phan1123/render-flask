from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():

    return """

    <html>

    <body style="background:black;color:white;text-align:center;">

    <h1>THANG WEB ONLINE 🚀</h1>

    <h2>Flask Render OK 😄</h2>

    </body>

    </html>

    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)