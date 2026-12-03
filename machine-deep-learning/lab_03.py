'''
Lab3 - ML&DL - 261203
'''
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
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

# Ex 4

def mlp_confusious_says():
    X_scaled = X / 16.0
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, stratify=y)

    mlp = MLPClassifier(hidden_layer_sizes=(50,), max_iter=1000,
        random_state=42)
    mlp.fit(X_train, y_train)

    y_pred = mlp.predict(X_test)
    cm = confusion_matrix(y_test, y_pred)

    print(cm)

# mlp_confusious_says()

'''
[[35  0  0  0  1  0  0  0  0  0]
 [ 0 34  0  0  0  0  0  0  2  0]
 [ 0  0 35  0  0  0  0  0  0  0]
 [ 0  0  0 37  0  0  0  0  0  0]
 [ 0  0  0  0 36  0  0  0  0  0]
 [ 0  0  0  0  0 37  0  0  0  0]
 [ 0  0  0  0  0  0 35  0  1  0]
 [ 0  0  0  0  0  0  0 36  0  0]
 [ 0  2  0  0  0  0  0  0 33  0]
 [ 0  0  0  0  0  0  0  0  0 36]]
'''

# Ex 5

def smol_or_big_brain():
    X_scaled = X / 16.0
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, stratify=y)

    network_conf = [(5,), (20,), (100,), (100, 50)]
    for b in network_conf:
        mlp = MLPClassifier(hidden_layer_sizes=b, max_iter=1000,
            random_state=42)
        mlp.fit(X_train, y_train)

        print('brain config:', b, mlp.score(X_test, y_test))

# smol_or_big_brain()

'''
(5,) raised ConvergenceWarning
brain config: (5,) 0.9277777777777778
brain config: (20,) 0.9805555555555555
brain config: (100,) 0.9805555555555555
brain config: (100, 50) 0.9805555555555555
'''
# (5,) raised convergance warning and result differs
# we see that the results are identical for >=(20,)

# Ex 6

def plot_brain():
    X_scaled = X / 16.0
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, stratify=y)

    mlp = MLPClassifier(hidden_layer_sizes=(50,), max_iter=1000,
        random_state=42)
    mlp.fit(X_train, y_train)

    plt.plot(mlp.loss_curve_)
    plt.xlabel = 'epoch'
    plt.ylabel = 'loss'

    plt.show()

# plot_brain()