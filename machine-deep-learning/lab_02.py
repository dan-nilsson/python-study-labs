'''
Lab 2 - ML&DL - 261201
'''
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.linear_model import (LinearRegression,
    LogisticRegression)
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.preprocessing import StandardScaler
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

# for i,p in enumerate(proba, 1):
    # print(  f'customer#{i}, prob stay: {round(p[0] * 100)}%'
            # f' prob leave: {round(p[1] * 100)}%')

# Ex 9
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

# print(model.score(X_test, y_test))
# print(accuracy_score(y_test, model.predict(X_test)))
# 0.855 0.855 . almost same a linearregression

# Ex 10
tree = export_text(model, feature_names=list(X_test.columns))
# print(tree)
'''
|--- days_since_last_order <= 185.50
|   |--- orders_last_year <= 4.50
|   |   |--- days_since_last_order <= 78.00
|   |   |   |--- class: 0
|   |   |--- days_since_last_order >  78.00
|   |   |   |--- class: 1
|   |--- orders_last_year >  4.50
|   |   |--- days_since_last_order <= 97.50
|   |   |   |--- class: 0
|   |   |--- days_since_last_order >  97.50
|   |   |   |--- class: 0
|--- days_since_last_order >  185.50
|   |--- days_since_last_order <= 245.00
|   |   |--- days_since_last_order <= 204.00
|   |   |   |--- class: 1
|   |   |--- days_since_last_order >  204.00
|   |   |   |--- class: 0
|   |--- days_since_last_order >  245.00
|   |   |--- class: 1
'''

# Ex 11
X = churn[['orders_last_year', 'avg_order_value']]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

kmeans = KMeans(n_clusters=3, n_init=10, random_state=42)
labels = kmeans.fit_predict(X_scaled)

predict = X.copy()
predict['cluster'] = labels
# print(predict['cluster'].value_counts())
'''
0    527   Few order last year. mean < 6 orders
1    291   Many orders last year. mean > 11 orders
2    182   High order value. mean > 960 kr
'''

groups = (predict.groupby('cluster')
            [['orders_last_year', 'avg_order_value']].mean())
# print(groups)
'''
         orders_last_year  avg_order_value
cluster                                   
0                5.633776       456.333966
1               11.079038       460.463918
2                7.763736       960.219780
'''

# Ex 12 - Challenge

X = churn.drop(columns=['customer_id', 'churned'])
y = churn['churned']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

for k in [1, 5, 15]:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train, y_train)

    print(f'knn accuracy k={k}: {knn.score(X_test, y_test)}')

'''
knn accuracy k=1: 0.73
knn accuracy k=5: 0.83
knn accuracy k=15: 0.855 <- 15 most accurate
'''