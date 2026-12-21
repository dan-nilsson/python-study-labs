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

r = ollama.chat(model='llama3.2', messages=[{'role': 'user', 'content': 'Tell a knock-knock joke.'}])
# print(r.message.content)

# Ex 1

print(  'scikit-learn --version', sklearn.__version__, 
        '\npandas --version', pd.__version__)
print(df.head())



