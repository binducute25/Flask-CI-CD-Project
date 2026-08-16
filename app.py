from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
        return {
             "application": "Flask CI/CD Demo",
             "developer": "Bindu Priya N",
             "version": "1.0.0",
             "status": "Online",
             "environment": "Development" 
        }

@app.route("/health")
def status():
    return {
        "status": "Healthy",
        "timestamp": datetime.now(),
        "environment": "Development"
    }


@app.route("/version")
def version():
        return {
             "application": "Flask CI/CD Demo",
             "version": "1.0.0",
             "build": "001"
        }

if __name__ == "__main__" :
 app.run(host="0.0.0.0", port=5000, debug=True)
