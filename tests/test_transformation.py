import pandas as pd
from transformation.metrics import add_batting_metrics
from transformation.validation import validate_batting

def test_strike_rate_calculation():
    frame=pd.DataFrame([{"player_name":"MS Dhoni","runs":50,"balls_faced":25,"dismissal":"caught"}])
    result=add_batting_metrics(frame)
    assert result.iloc[0]["strike_rate_in_dataset"] == 200

def test_validation_accepts_valid_row():
    frame=pd.DataFrame([{"match_id":"m1","match_date":"2020-01-01","runs":10,"balls_faced":8,"player_name":"MS Dhoni"}])
    assert validate_batting(frame)[0]

def test_validation_rejects_negative_runs():
    frame=pd.DataFrame([{"match_id":"m1","match_date":"2020-01-01","runs":-1,"balls_faced":8,"player_name":"MS Dhoni"}])
    ok, errors=validate_batting(frame)
    assert not ok and "Negative runs found" in errors
