'''
Lab 1 - LLMs & Promting - 261221
'''

from pathlib import Path

import matplotlib.pyplot as plt
import ollama
import pandas as pd
import sklearn

DATA = Path(__file__).parent
df = pd.read_csv(DATA / 'data' / 'apartments.csv')

# r = ollama.chat(model='llama3.2', messages=[{'role': 'user', 'content': 'Tell a knock-knock joke.'}])
# print(r.message.content)

# Ex 1

print(  'scikit-learn --version', sklearn.__version__, 
        '\npandas --version', pd.__version__)

# Ex 2

print(df.head())
print(df.shape)

# Ex 3

pd.set_option('display.float_format', '{:.2f}'.format)
print(df['price_kr'].describe())

# Ex 4

district_avg_price = (df.groupby('district')['price_kr']
                        .agg('mean')
                        .sort_values(ascending=False))
print(district_avg_price)

# Ex 5

'''
target y = price_kr
features = area_m2, rooms, district

regression
we're predicting a value
'''