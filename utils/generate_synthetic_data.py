
import numpy as np
import pandas as pd

def generate_synthetic_did_data(n=1000):
    np.random.seed(42)
    df = pd.DataFrame({
        'group': np.random.choice(['treatment', 'control'], size=n),
        'pre_period': np.random.normal(loc=100, scale=10, size=n),
        'post_period': np.nan
    })
    df['post_period'] = df['pre_period'] + np.where(df['group'] == 'treatment', 10, 2) + np.random.normal(0, 5, n)
    return df
