import pandas as pd
import matplotlib.pyplot as plt
import sklearn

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
