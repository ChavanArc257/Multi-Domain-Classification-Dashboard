from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np

app = Flask(__name__)
CORS(app)

# ------------------ LOAD MODELS ------------------
spam_model = pickle.load(open('models/spam_model.pkl', 'rb'))
sentiment_model = pickle.load(open('models/sentiment_model.pkl', 'rb'))
fraud_model = pickle.load(open('models/fraud_model.pkl', 'rb'))

spam_vectorizer = pickle.load(open('vectorizers/spam_vectorizer.pkl', 'rb'))
sent_vectorizer = pickle.load(open('vectorizers/sent_vectorizer.pkl', 'rb'))
scaler = pickle.load(open('vectorizers/scaler.pkl', 'rb'))

# ------------------ TEST ROUTE ------------------
@app.route('/')
def home():
    return "Flask is working!"

# ------------------ PREDICT ROUTE ------------------
@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json(force=True)
        task = data.get('task')

        # -------- TEXT TASKS --------
        if task in ['spam', 'sentiment']:
            text = data.get('input', '')

            if not text:
                return jsonify({'error': 'Empty input'})

            if task == 'spam':
                vec = spam_vectorizer.transform([text])
                result = spam_model.predict(vec)[0]
                return jsonify({
                    'prediction': 'Spam' if result == 1 else 'Not Spam'
                })

            elif task == 'sentiment':
                vec = sent_vectorizer.transform([text])
                result = sentiment_model.predict(vec)[0]
                return jsonify({
                    'prediction': str(result)
                })

        # -------- FRAUD TASK --------
        elif task == 'fraud':
            values = data.get('input')

            if not values:
                return jsonify({'error': 'No input provided'})

            values = np.array(values).reshape(1, -1)
            values = scaler.transform(values)

            result = fraud_model.predict(values)[0]
            return jsonify({
                'prediction': 'Fraud' if result == 1 else 'Normal'
            })

        return jsonify({'error': 'Invalid task'})

    except Exception as e:
        print("ERROR:", e)
        return jsonify({'error': str(e)})

# ------------------ RUN ------------------
if __name__ == "__main__":
    app.run(debug=True, port=5000)