import pandas as pd

def validate_batting(frame):
    required = ["match_id","match_date","runs","balls_faced","player_name"]
    missing = [c for c in required if c not in frame.columns]
    if missing: return False, [f"Missing columns: {missing}"]
    errors=[]
    if (pd.to_numeric(frame["runs"], errors="coerce") < 0).any(): errors.append("Negative runs found")
    if (pd.to_numeric(frame["balls_faced"], errors="coerce") < 0).any(): errors.append("Negative balls faced found")
    if frame["match_id"].isna().any(): errors.append("Null match_id found")
    return not errors, errors
