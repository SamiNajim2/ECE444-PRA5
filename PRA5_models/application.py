from flask import Flask, request, jsonify
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle

application = Flask(__name__)  


with open('basic_classifier.pkl', 'rb') as fid:
    loaded_model = pickle.load(fid)

with open('count_vectorizer.pkl', 'rb') as vd:
    vectorizer = pickle.load(vd)


@application.route("/")
def home():
    return "Fake News API is running!"


@application.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True) or {}
    text = data.get("text", "")
    pred = loaded_model.predict(vectorizer.transform([text]))[0]
    if isinstance(pred, str):
        pred = 1 if pred.strip().upper() == "FAKE" else 0
    return jsonify({"prediction": int(pred)})


if __name__ == "__main__":
    application.run(host="0.0.0.0", port=8080)
