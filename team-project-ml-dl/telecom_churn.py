from pathlib import Path

import pandas as pd
from sklearn.compose import TransformedTargetRegressor
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor
from sklearn.neural_network import MLPRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeRegressor

DATA = Path(__file__).parent
churn = pd.read_csv(DATA / 'data/telco_churn_clean.csv')


X = pd.get_dummies(
        churn.drop(columns=['customerID', 'Churn', 'gender']), 
        columns=['Contract', 'PaymentMethod'], 
        dtype=int)

y = churn['Churn']

#dataset split 60/20/20 train,test,validate

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

X_train, X_val, y_train, y_val = train_test_split(
    X_train, y_train, test_size=0.25)


def initial_logreg():

    logreg = LogisticRegression(max_iter=5000)
    logreg.fit(X_train, y_train)

    print(  'logreg score:',
            round(  logreg.score(X_test, y_test),
                    ndigits=4))

initial_logreg()


def decision_tree_scaled():

    for n in [3, 5, 7, 11]:
        dec_tree_scaled_pipe = make_pipeline(
            StandardScaler(), 
            TransformedTargetRegressor(
                regressor=DecisionTreeRegressor(
                    max_depth=n, random_state=42),
                transformer=StandardScaler(),
            )
        )
        dec_tree_scaled_pipe.fit(X_train, y_train)

        print(  'Decision Tree at', n, 'depth, score:',
                round(dec_tree_scaled_pipe.score(X_test, y_test),
                    ndigits=4))

decision_tree_scaled()


def knn_scaled():

    for k in [5, 10, 15]:
        knn_scaled_pipe = make_pipeline(
            StandardScaler(), 
            TransformedTargetRegressor(
                regressor=KNeighborsRegressor(n_neighbors=k),
                transformer=StandardScaler(),
            )
        )
        knn_scaled_pipe.fit(X_train, y_train)

        print(  'Knn score at', k, 'neighbours:',
                round(knn_scaled_pipe.score(X_test, y_test),
                    ndigits=4))

knn_scaled()


def mlp_scaled():

    network = [(5,), (20,), (100,), (100, 50)]
    for n in network:
        mlp_scaled_pipe = make_pipeline(
            StandardScaler(), 
            TransformedTargetRegressor(
                regressor=MLPRegressor(
                    hidden_layer_sizes=n, 
                    max_iter=10000, 
                    random_state=42),
                transformer=StandardScaler(),
            )
        )
        mlp_scaled_pipe.fit(X_train, y_train)
        print(  'MLP network', n, 'score:',
                round(mlp_scaled_pipe.score(X_test, y_test),
                    ndigits=4))

mlp_scaled()


def ridge_scaled():
    knn_scaled_pipe = make_pipeline(
        StandardScaler(), 
        TransformedTargetRegressor(
            regressor=Ridge(),
            transformer=StandardScaler(),
        )
    )
    knn_scaled_pipe.fit(X_train, y_train)
    print(  'Ridge score:',
            round(knn_scaled_pipe.score(X_test, y_test),
                ndigits=4))

ridge_scaled()

#todo
#build output func
#output into dataframe for notebook
#work on report
#refine project1
#do validation split
#true 60/20/20
#run it all with the val
#find new suitable model
#find out deadline
#deliver git link