'''
Lab3 - ML&DL - 261203
'''
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

DATA = Path(__file__).parent
churn = pd.read_csv(DATA / 'data/churn.csv')
digits = load_digits()

X, y = digits.data, digits.target

# Ex 1
def look_at_data() :
    print(digits.data.shape)
    print(digits.target[:10])

    plt.imshow(digits.images[0], cmap='Greys')
    plt.show()

# look_at_data()

# Ex 2

def digits_logreg():
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)

    logreg = LogisticRegression(max_iter=5000)
    logreg.fit(X_train, y_train)

    print(logreg.score(X_test, y_test)) # 0.95833..

# digits_logreg()

# Ex 3 

def digits_mlp():
    X_scaled = X / 16.0
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, stratify=y)

    mlp = MLPClassifier(hidden_layer_sizes=(50,), max_iter=1000,
        random_state=42)
    mlp.fit(X_train, y_train)

    print(mlp.score(X_test, y_test)) # 0.9833..

# digits_mlp()
