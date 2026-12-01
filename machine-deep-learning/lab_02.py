'''
Lab 2 - ML&DL - 261201
'''
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from pathlib import Path

DATA = Path(__file__).parent
apartments = pd.read_csv(DATA / 'data/apartments.csv')
churn = pd.read_csv(DATA / 'data/churn.csv')

# Ex 1
district = pd.get_dummies(apartments['district'], dtype=int)
# print(district)

apartments_num = apartments.drop(columns=['district']).join(district)
X = apartments_num.drop(columns=['price_kr'])
# print(X)
y = apartments['price_kr']

# Ex 2
train, test = train_test_split(
    apartments_num, test_size=0.2, random_state=42)

# print(train, test) # (320,13) (80,13)

# Ex 3

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

print(model.score(X_test, y_test)) # 0.932

# Ex 4

