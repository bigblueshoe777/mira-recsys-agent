from src.mira.agent import recommend

def test_recommend_top3():
    res = recommend({'genre':'Sci-Fi','year_min':2018,'k':3})
    assert len(res) >= 1
    assert 'score' in res.columns
