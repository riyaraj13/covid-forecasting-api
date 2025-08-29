import pandas as pd
import numpy as np

def load_data(path):
    return pd.read_csv(path)

def preprocess(data):
    # Example preprocessing placeholder
    return data.dropna()
