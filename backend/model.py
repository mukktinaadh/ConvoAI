import os
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import numpy as np

MODEL_PATH = os.path.join(os.path.dirname(__file__), "saved_model", "model.pkl")

class IntentClassifier:
    """Handles the configuration, training, saving, and inference for the Intent model."""
    def __init__(self):
        self.pipeline = None
        self.classes = []

    def build_pipeline(self):
        """Build the combined TF-IDF and Logistic Regression pipeline."""
        self.pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(ngram_range=(1, 2))),
            ('clf', LogisticRegression(random_state=42, max_iter=200, class_weight='balanced'))
        ])

    def train(self, X, y):
        """Train the model pipeline on preprocessed data."""
        if not self.pipeline:
            self.build_pipeline()
        self.pipeline.fit(X, y)
        self.classes = self.pipeline.classes_

    def save_model(self, path=MODEL_PATH):
        """Save the trained model pipeline and classes to disk using pickling."""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'wb') as f:
            pickle.dump({
                'pipeline': self.pipeline,
                'classes': self.classes
            }, f)

    def load_model(self, path=MODEL_PATH):
        """Load the trained model pipeline from disk."""
        if not os.path.exists(path):
            raise FileNotFoundError(f"Model file not found at {path}. Please train the model first.")
        with open(path, 'rb') as f:
            data = pickle.load(f)
            self.pipeline = data['pipeline']
            self.classes = data['classes']

    def predict(self, text):
        """
        Predict intent and return class with probability. 
        Expects a single preprocessed text string.
        """
        if not self.pipeline:
            raise ValueError("Model is not initialized or loaded.")
        
        # Predicting probabilities
        proba = self.pipeline.predict_proba([text])[0]
        max_idx = np.argmax(proba)
        top_intent = self.pipeline.classes_[max_idx]
        top_prob = proba[max_idx]
        
        return top_intent, top_prob
