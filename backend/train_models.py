import pandas as pd
import pickle
import os

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import StandardScaler

# ✅ Create folders if not exist
os.makedirs('models', exist_ok=True)
os.makedirs('vectorizers', exist_ok=True)

# ------------------ SPAM MODEL ------------------
spam_data = pd.read_csv('../datasets/spam.csv', encoding='latin-1')

spam_data = spam_data[['v1', 'v2']]
spam_data.columns = ['label', 'text']

spam_data = spam_data.dropna()
spam_data['text'] = spam_data['text'].astype(str)

# CLEAN LABELS
spam_data['label'] = spam_data['label'].str.strip().str.lower()
spam_data['label'] = spam_data['label'].map({'ham': 0, 'spam': 1})

print(spam_data['label'].unique())

spam_vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
X_spam = spam_vectorizer.fit_transform(spam_data['text'])
y_spam = spam_data['label']

spam_model = MultinomialNB(alpha=0.5)
spam_model.fit(X_spam, y_spam)


# ------------------ SENTIMENT MODEL ------------------
sentiment_data = pd.read_csv('../datasets/sentiment.csv', encoding='latin-1')

sentiment_data = sentiment_data.dropna()
sentiment_data['text'] = sentiment_data['text'].astype(str)

# ⚠️ IMPORTANT FIX
sentiment_data['label'] = sentiment_data['sentiment']

sent_vectorizer = TfidfVectorizer()
X_sent = sent_vectorizer.fit_transform(sentiment_data['text'])
y_sent = sentiment_data['label']

sentiment_model = SVC()
sentiment_model.fit(X_sent, y_sent)

# ------------------ FRAUD MODEL ------------------
fraud_data = pd.read_csv('../datasets/fraud.csv')

X_fraud = fraud_data.drop('Class', axis=1)
y_fraud = fraud_data['Class']

scaler = StandardScaler()
X_fraud = scaler.fit_transform(X_fraud)

# train
fraud_model = DecisionTreeClassifier()
fraud_model.fit(X_fraud, y_fraud)

# ------------------ SAVE ------------------
# SAVE MODELS
pickle.dump(spam_model, open('models/spam_model.pkl', 'wb'))
pickle.dump(sentiment_model, open('models/sentiment_model.pkl', 'wb'))
pickle.dump(fraud_model, open('models/fraud_model.pkl', 'wb'))

# SAVE VECTORIZERS (SEPARATE)
pickle.dump(spam_vectorizer, open('vectorizers/spam_vectorizer.pkl', 'wb'))
pickle.dump(sent_vectorizer, open('vectorizers/sent_vectorizer.pkl', 'wb'))

# SAVE SCALER
pickle.dump(scaler, open('vectorizers/scaler.pkl', 'wb'))

print("✅ Models trained and saved!")