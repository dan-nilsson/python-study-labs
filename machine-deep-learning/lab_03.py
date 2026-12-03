'''
Lab3 - ML&DL - 261203
'''

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

DATA = Path(__file__).parent
digits = load_digits()
churn = pd.read_csv(DATA / 'data/churn.csv')

# Ex 1