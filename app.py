from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "this is our 2nd jenkins project 2 \n    This is a simple Flask application for managing student information.\n    "   
    

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
