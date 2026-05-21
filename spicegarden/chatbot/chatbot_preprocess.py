import re
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords, wordnet
from nltk.stem import WordNetLemmatizer
from nltk import pos_tag
 
for res in ['punkt','stopwords','wordnet','averaged_perceptron_tagger','omw-1.4']:
   nltk.download(res, quiet=True)
 
lemmatizer = WordNetLemmatizer()
 
# Keep negation words — critical for complaint vs positive intents
STOP_WORDS = set(stopwords.words('english'))
NEGATION   = {'not','no','never','cannot','cant','dont',"don't","can't","won't"}
STOP_WORDS -= NEGATION
 
def _get_pos(tag):
   if tag.startswith('J'): return wordnet.ADJ
   if tag.startswith('V'): return wordnet.VERB
   if tag.startswith('R'): return wordnet.ADV
   return wordnet.NOUN
 
def preprocess(text):
   """Clean and normalise user input for the classifier."""
   text = text.lower().strip()
   text = re.sub(r'[^a-zA-Z\s]', ' ', text)
   text = re.sub(r'\s+', ' ', text).strip()
   tokens = word_tokenize(text)
   tokens = [t for t in tokens if t not in STOP_WORDS and len(t) > 1]
   tagged = pos_tag(tokens)
   tokens = [lemmatizer.lemmatize(w, _get_pos(p)) for w, p in tagged]
   return ' '.join(tokens)
 
# ---- Quick tests ----
tests = [
   ('I want to BOOK a table for 4 people on Saturday!!!',   'booking'),
   ('What time do you open on Sunday?',                      'hours'),
   ('The food was terrible and I am NOT happy at all',       'complaint'),
   ('Thanks goodbye!!',                                      'farewell'),
]
print('=== Preprocessing Tests ===')
for raw, expected_intent in tests:
   cleaned = preprocess(raw)
   print(f'[{expected_intent:16s}] {raw[:45]:46s} -> "{cleaned}"')