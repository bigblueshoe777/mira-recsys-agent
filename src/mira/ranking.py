import pandas as pd

def rank(df: pd.DataFrame, boost_recent=True):
    score = (df['year'] - df['year'].min()) if boost_recent else 1
    return df.assign(score=score).sort_values('score', ascending=False)
