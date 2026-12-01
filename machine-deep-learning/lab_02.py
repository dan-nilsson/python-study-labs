'''
Lab 2 - ML&DL - 261201
'''
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import accuracy_score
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

# print(model.score(X_test, y_test)) # 0.932

# Ex 4
coefs = pd.Series(model.coef_, index=X.columns)

# print(coefs)
# Balcony adds: 146k, each km from center: -109k

# Ex 5
query = {   
    'area_m2': 65, 'rooms': 3, 'floor': 2, 
    'year_built': 1995, 'Luthagen': 1, 
    'distance_center_km': 1.8, 
    'balcony': 1, 'monthly_fee_kr': 3500
}

X_new = X.iloc[0:1].copy(deep=True)
X_new.loc[:] = 0
X_new.loc[0, list(query)] = list(query.values())

# print(X_new)
predict_price = model.predict(X_new)
# print(f'price prediction: {predict_price[0]} SEK')
# 3.297M SEK

# Ex 6
# print(churn['churned'].value_counts())
# 0    834, 1    166

# Ex 7
X = churn.drop(columns=['customer_id', 'churned'])
y = churn['churned']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# print(model.score(X_test, y_test))
# print(accuracy_score(y_test, model.predict(X_test)))
# 0.86 0.86

# Ex 8
proba = model.predict_proba(X_test[:5])

for i,p in enumerate(proba, 1):
    print(  f'customer#{i}, prob stay: {round(p[0] * 100)}%'
            f' prob leave: {round(p[1] * 100)}%')

# Ex 9
