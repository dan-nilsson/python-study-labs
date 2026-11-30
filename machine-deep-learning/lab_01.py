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