
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Jenkins CI/CD Project</title>
        </head>
        <body>
            <h1>Application Deployed Successfully!</h1>
            <h2>CI/CD Pipeline using Jenkins, Docker and AWS</h2>
            <p>Welcome to my DevOps project.</p>
        </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Flask CI/CD Application"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
