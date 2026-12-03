'''
Lab3 - ML&DL - 261203
'''
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.compose import TransformedTargetRegressor
from sklearn.datasets import load_digits
from sklearn.linear_model import (
    LinearRegression, LogisticRegression, Ridge)
from sklearn.metrics import confusion_matrix, recall_score
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier, MLPRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

DATA = Path(__file__).parent
churn = pd.read_csv(DATA / 'data/churn.csv')
apartments = pd.read_csv(DATA / 'data/apartments.csv')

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
    print('n_iter:', mlp.n_iter_)

    plt.plot(mlp.loss_curve_)
    plt.xlabel = 'epoch'
    plt.ylabel = 'loss'

    plt.show()

# plot_brain()
# loss start high (~2.5) then drops quickly (~0.25 at ~50 epochs)
# loss -> 0 with a flat curve and stopping at n_iter=353 epochs

# Ex 7

def first_wrong():
    X_scaled = X / 16.0
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, stratify=y)

    mlp = MLPClassifier(hidden_layer_sizes=(50,), max_iter=1000,
        random_state=42)
    mlp.fit(X_train, y_train)
    y_pred = mlp.predict(X_test)

    train_len = len(y_train)
    first_i = 0
    wrong, wrong_i, digits_i = [], [], []

    for i,p in enumerate(y_pred):
        if p != y_test[i]: 
            if not first_i: first_i = train_len+i
            wrong.append(f'index: {train_len+i:4} guess: {p} correct: {y_test[i]}')
            digits_i.append(train_len+i)
            wrong_i.append(i)
    
    print('first wrong guess index:', first_i)
    print('wrong guesses:', *wrong, sep='\n')

    plt.imshow(digits.images[first_i], cmap='Greys')
    plt.title('clearly a 6')
    plt.show()

    fig, axes = plt.subplots(2, 3, figsize=(10, 5))
    for ax, image, g_label, c_label in zip(
            axes.flat, digits.images[digits_i], y_pred[wrong_i], y_test[wrong_i]):
        ax.imshow(image, cmap='gray_r')
        ax.set_title(f'Guess: {g_label} Correct: {c_label}')
        ax.axis('off')

    plt.tight_layout()
    plt.show()

# first_wrong()
'''
first wrong guess index: 36
wrong guesses:
index:  36 guess: 8 correct: 6
index:  51 guess: 1 correct: 8
index:  89 guess: 8 correct: 1
index: 127 guess: 1 correct: 8
index: 140 guess: 4 correct: 0
index: 228 guess: 8 correct: 1
'''
# I would have guessed 6. No lines in upper-right so not an 8.
# Looking at the rest of the wrong guesses they are not easily correctly guessed.

# Ex 8

def scaling_matters():
    X = churn.drop(columns=['customer_id', 'churned'])
    y = churn['churned']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)

    mlp = MLPClassifier(hidden_layer_sizes=(20,), max_iter=1000, random_state=42)
    mlp.fit(X_train, y_train)
    y_pred = mlp.predict(X_test)
    recall = recall_score(y_test, y_pred)


    mlp_pipeline = make_pipeline(
        StandardScaler(),
        MLPClassifier(hidden_layer_sizes=(20,), max_iter=1000, random_state=42)
    )
    mlp_pipeline.fit(X_train, y_train)
    y_pipe_pred = mlp_pipeline.predict(X_test)
    pipe_recall = recall_score(y_test, y_pipe_pred)

    print('non-scaled acc:', mlp.score(X_test, y_test))
    print('non-scaled recall:', f'{recall:.3f}')
    print('scaled mlp acc:', mlp_pipeline.score(X_test, y_test))
    print('scaled mlp recall:', f'{pipe_recall:.3f}')

# scaling_matters()
'''
non-scaled acc: 0.85
non-scaled recall: 0.121
scaled mlp acc: 0.85
scaled mlp recall: 0.242
'''

# Ex 9

# I would recommend staying with LogisticalRegression
# 1. There are only a few variables where adjusting weights manually is possible
# 2. The results are equivilant and far less computationally expensive.
# 3. It's not a black box. You can more easily deduce reasoning for potential outliers.

# Ex 10 - Challenge

def apartments_reg_compare():
    district = pd.get_dummies(apartments['district'], dtype=int)
    X = (apartments
        .drop(columns=['district', 'price_kr'])
        .join(district))
    y = apartments['price_kr']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)

    mlp_pipe = make_pipeline(
        StandardScaler(),
        MLPRegressor(
            hidden_layer_sizes=(50, 50), max_iter=10000, random_state=42)
    )
    mlp_pipe.fit(X_train, y_train)

    linreg = LinearRegression()
    linreg.fit(X_train, y_train)

    mlp_pipe_yscale = make_pipeline(
        StandardScaler(),  # scales X
        TransformedTargetRegressor(
            regressor=MLPRegressor(
                hidden_layer_sizes=(50, 50), max_iter=10000, random_state=42),
            transformer=StandardScaler(),  # scales y
        )
    )
    mlp_pipe_yscale.fit(X_train, y_train)

    ridge_pipe_yscale = make_pipeline(
        StandardScaler(),  # scales X
        TransformedTargetRegressor(
            regressor=Ridge(),
            transformer=StandardScaler(),  # scales y
        )
    )
    ridge_pipe_yscale.fit(X_train, y_train)

    print(f'{'mlpreg R²:':20}', mlp_pipe.score(X_test, y_test))
    print(f'{'linreg R²:':20}', linreg.score(X_test, y_test))
    print(f'{'mlp y_scaled R²:':20}', mlp_pipe_yscale.score(X_test, y_test))
    print(f'{'ridge y_scaled R²:':20}', ridge_pipe_yscale.score(X_test, y_test))

# apartments_reg_compare()

# had to raise max_iter=10000 to get resonable results
# on my poor laptop
'''
mlpreg R²:           0.9097301526133561
linreg R²:           0.9319717836355158
mlp y_scaled R²:     0.9103274142545627
ridge y_scaled R²:   0.9330824259870261
'''
# LinearRegression is better on a small dataset
# scaling y we see a small improvement in MLPRegressor
# and using Ridge and y scaling we see 
# a small improvement even over LinearRegression