import string
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

# Setup NLTK resources
# During the very first run, NLTK will download these resources if they don't exist
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('tokenizers/punkt_tab')
    nltk.data.find('corpora/stopwords')
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('punkt')
    nltk.download('punkt_tab')
    nltk.download('stopwords')
    nltk.download('wordnet')

lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

def preprocess_text(text: str) -> str:
    """
    Preprocess the text by tokenizing, lowercasing, removing stopwords,
    removing punctuation, and lemmatizing the words.
    """
    if not text:
        return ""

    # 1. Lowercase
    text = text.lower()
    
    # 2. Tokenization
    tokens = word_tokenize(text)
    
    # 3. Remove punctuation
    tokens = [t for t in tokens if t not in string.punctuation]
    
    # 4. Remove stopwords and lemmatize
    cleaned_tokens = [
        lemmatizer.lemmatize(t)
        for t in tokens
        if t not in stop_words
    ]
    
    return " ".join(cleaned_tokens)
