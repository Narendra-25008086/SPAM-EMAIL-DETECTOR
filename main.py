from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import os

app = Flask(__name__)
CORS(app)

# Train model
def train_model():
    df = pd.read_csv("spam.csv", encoding="latin-1")
    df = df[['v1', 'v2']]
    df.columns = ['label', 'message']

    X = df["message"]
    y = df["label"]

    vectorizer = CountVectorizer()
    X_vector = vectorizer.fit_transform(X)

    model = MultinomialNB()
    model.fit(X_vector, y)

    return model, vectorizer

model, vectorizer = train_model()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json["message"]
    vector = vectorizer.transform([data])
    prediction = model.predict(vector)[0]

    if prediction.lower() == "spam":
        result = "Spam 🚨"
    else:
        result = "Not Spam ✅"

    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))