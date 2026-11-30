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