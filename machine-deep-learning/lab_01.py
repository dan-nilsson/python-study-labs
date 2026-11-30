import pandas as pd
import matplotlib.pyplot as plt
import sklearn

from sklearn.linear_model import LinearRegression
from pathlib import Path

DATA = Path(__file__).parent
apartments = pd.read_csv(DATA / 'data/apartments.csv')
churn = pd.read_csv(DATA / 'data/churn.csv')
pd.set_option('display.float_format', lambda x: f'{x:.2f}')

# Ex 1
print(f'{sklearn.__version__} and {pd.__version__}')

# Ex 2
print(apartments.head())
print(apartments.shape)

# Ex 3
print(apartments['price_kr'].describe())

# Ex 4
exp_district = (apartments.groupby(['district'])['price_kr'].agg('mean')
                .sort_values(ascending=False))
print(exp_district)

# Ex 5
# To predict price_kr we would use -
# X features: area_m2, rooms, district
# y label: price_kr
# Regression. We are predicting a value.

# Ex 6
'''
a) Unsupervised - Regression
b) Supervised - Classification
c) Unsupervised - Classification
d) Supervised - Regression
e) Supervised - Classification
f) Unsupervised - Classification
'''

# Ex 7
plt.scatter(apartments['area_m2'], apartments['price_kr'])

plt.title('Apartment square-metre to price (SEK)')
plt.xlabel('area (m2)')
plt.ylabel('price (SEK)')

# plt.show()

# Ex 8
X = apartments[['area_m2']]
y = apartments[['price_kr']]

model = LinearRegression()
model.fit(X, y)

print('coef_:', *model.coef_[0])
print('intercept_:', *model.intercept_)

# Ex 9
price_predict_70_kvm = model.predict([[70]])
print(*price_predict_70_kvm[0])

# Ex 10
triple_double = model.predict([[30],[70],[120]])
femtio, sjuttio, hundratjugo= triple_double
print(*triple_double)
print('30 to 70', 'difference 50, coef calc:', *model.coef_[0] * 50, 
      'price delta', sjuttio[0] - femtio[0])
print('70 to 120', 'difference 50, coef calc:', *model.coef_[0] * 50, 
      'price delta', hundratjugo[0] - sjuttio[0])

# Ex 11 - Challenge

X = apartments[['area_m2', 'distance_center_km']]
y = apartments['price_kr']

c_model = LinearRegression()
c_model.fit(X, y)

print('coef:', c_model.coef_[0], 'intercept:', c_model.intercept_)

X_1km = pd.DataFrame({'area_m2': [70], 'distance_center_km': [1]})
X_8km = pd.DataFrame({'area_m2': [70], 'distance_center_km': [8]})

price_70kvm_1km = c_model.predict(X_1km)
price_70kvm_8km = c_model.predict(X_8km)

for p in [(70,1,price_70kvm_1km), (70,8,price_70kvm_8km)]:
    print(  f'Prediction apartment price: {p[0]}kvm {p[1]}km distance to center '
            f'{round(p[2][0])}')
        
print('difference in price ', round(price_70kvm_1km[0] - price_70kvm_8km[0]))

# 1km: 3.503M 8km: 2.714M diff: 788,863SEK