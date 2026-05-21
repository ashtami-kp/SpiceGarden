import numpy as np
import pickle
import matplotlib.pyplot as plt
from collections import Counter
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay
from chatbot_intents import INTENTS
from chatbot_preprocess import preprocess
 
# ---- Build training corpus ----
X_raw, y = [], []
for intent, data in INTENTS.items():
   for example in data['examples']:
       X_raw.append(example)
       y.append(intent)
 
X = [preprocess(t) for t in X_raw]
 
print(f'Total training samples: {len(X)}')
print('Samples per intent:')
for intent, count in Counter(y).most_common():
   bar = '█' * count
   print(f'  {intent:20s} {bar} ({count})')
 
# ---- Stratified Train/Test Split ----
X_tr, X_te, y_tr, y_te = train_test_split(
   X, y, test_size=0.2, stratify=y, random_state=42)
 
# ---- Define classifiers ----
tfidf_params = dict(ngram_range=(1,2), max_features=2000, sublinear_tf=True)
 
classifiers = {
   'Logistic Regression': Pipeline([
       ('tfidf', TfidfVectorizer(**tfidf_params)),
       ('clf',   LogisticRegression(C=5.0, max_iter=1000, random_state=42))
   ]),
   'Naive Bayes': Pipeline([
       ('tfidf', TfidfVectorizer(ngram_range=(1,2), max_features=2000)),
       ('clf',   MultinomialNB(alpha=0.3))
   ]),
   'Random Forest': Pipeline([
       ('tfidf', TfidfVectorizer(ngram_range=(1,2), max_features=2000)),
       ('clf',   RandomForestClassifier(n_estimators=200, random_state=42))
   ]),
}
 
# ---- 5-Fold Cross-Validation ----
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
print('\n=== 5-Fold Cross-Validation ===')
best_name, best_score, best_model = None, 0, None
 
for name, pipe in classifiers.items():
   scores = cross_val_score(pipe, X, y, cv=skf, scoring='f1_weighted')
   mu, sd = scores.mean(), scores.std()
   print(f'{name:22s}: F1 = {mu:.4f} +/- {sd:.4f}')
   if mu > best_score:
       best_score, best_name, best_model = mu, name, pipe
 
print(f'\nBest model: {best_name} (CV F1={best_score:.4f})')
 
# ---- Retrain best model and evaluate on test set ----
best_model.fit(X_tr, y_tr)
y_pred = best_model.predict(X_te)
 
print('\n=== Test Set Classification Report ===')
print(classification_report(y_te, y_pred, zero_division=0))
 
# ---- Confusion Matrix ----
labels = list(INTENTS.keys())
cm = confusion_matrix(y_te, y_pred, labels=labels)
fig, ax = plt.subplots(figsize=(10,8))
ConfusionMatrixDisplay(cm, display_labels=labels).plot(ax=ax, colorbar=False)
ax.set_title(f'Intent Confusion Matrix — {best_name}')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('chatbot_confusion.png', dpi=100)
plt.show()
 
# ---- Save model ----
with open('chatbot_model.pkl', 'wb') as f:
   pickle.dump(best_model, f)
print('Model saved: chatbot_model.pkl')