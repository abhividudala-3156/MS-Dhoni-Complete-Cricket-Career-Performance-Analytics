import pandas as pd
from transformation.metrics import add_batting_metrics

def test_zero_balls_does_not_divide_by_zero():
    frame=pd.DataFrame([{"player_name":"MS Dhoni","runs":0,"balls_faced":0,"dismissal":None}])
    result=add_batting_metrics(frame)
    assert pd.isna(result.iloc[0]["strike_rate_in_dataset"])
