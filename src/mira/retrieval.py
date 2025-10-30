import pandas as pd

def load_catalog():
    return pd.DataFrame([
        {'id':1,'title':'Voyager','genre':'Sci-Fi','year':2019},
        {'id':2,'title':'Sunset Groove','genre':'Drama','year':2021},
        {'id':3,'title':'Neon Nights','genre':'Action','year':2017},
        {'id':4,'title':'Quiet Signals','genre':'Sci-Fi','year':2023},
    ])

def retrieve(catalog: pd.DataFrame, genre=None, year_min=None):
    df = catalog
    if genre:
        df = df[df['genre']==genre]
    if year_min:
        df = df[df['year']>=year_min]
    return df
