from flask import Flask
import joblib

app = Flask(__name__)
model = joblib.load("model.pkl")

@app.route("/")
def home():
    return "ML Model Deployed!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
