import json
from pathlib import Path
import pandas as pd
from config import RAW_API, RAW_CRICSHEET, PROCESSED, REPORTS
from transformation.metrics import add_batting_metrics

FORMAT_MAP = {"test":"Test", "odi":"ODI", "t20i":"T20I", "t20_leagues":"T20 League",
              "t20 league":"T20 League", "ipl":"IPL"}

def parse_cricsheet_file(path):
    try:
        obj = json.loads(Path(path).read_text(encoding="utf-8"))
        info = obj.get("info", {})
        dates = info.get("dates", [])
        match_date = dates[0] if dates else None
        teams = info.get("teams", [])
        event = info.get("event", {}) or {}
        competition = event.get("name") if isinstance(event, dict) else str(event or "")
        match_type = str(info.get("match_type", "")).upper()
        if competition and "INDIAN PREMIER LEAGUE" in competition.upper():
            fmt = "IPL"
        elif match_type in ("TEST", "ODI", "T20"):
            fmt = {"TEST":"Test", "ODI":"ODI", "T20":"T20I"}.get(match_type, match_type)
            if fmt == "T20I" and info.get("team_type") == "club":
                fmt = "T20 League"
        else:
            fmt = "T20 League" if match_type == "T20" else match_type.title()
        venue = info.get("venue")
        match_id = Path(path).stem
        batting, bowling = [], []
        innings_list = obj.get("innings", [])
        for inn_no, inn in enumerate(innings_list, start=1):
            batting_team = inn.get("team")
            opponent = next((t for t in teams if t != batting_team), None)
            batter_stats = {}
            bowler_stats = {}
            for over in inn.get("overs", []):
                for delivery in over.get("deliveries", []):
                    batter = delivery.get("batter")
                    bowler = delivery.get("bowler")
                    runs = delivery.get("runs", {})
                    batter_runs = int(runs.get("batter", 0) or 0)
                    extras = delivery.get("extras", {}) or {}
                    is_wide = "wides" in extras
                    is_noball = "noballs" in extras
                    if batter:
                        s = batter_stats.setdefault(batter, {"runs":0,"balls":0,"fours":0,"sixes":0,"dismissal":None})
                        s["runs"] += batter_runs
                        if not is_wide:
                            s["balls"] += 1
                        if batter_runs == 4: s["fours"] += 1
                        if batter_runs == 6: s["sixes"] += 1
                    if bowler:
                        b = bowler_stats.setdefault(bowler, {"runs_conceded":0,"legal_balls":0,"wickets":0})
                        b["runs_conceded"] += int(extras.get("byes",0) or 0) * 0
                        b["runs_conceded"] += int(runs.get("total",0) or 0) - int(extras.get("byes",0) or 0) - int(extras.get("legbyes",0) or 0) - int(extras.get("penalty",0) or 0)
                        if not is_wide and not is_noball: b["legal_balls"] += 1
                    for wicket in delivery.get("wickets", []):
                        kind = wicket.get("kind")
                        player_out = wicket.get("player_out")
                        if player_out in batter_stats:
                            batter_stats[player_out]["dismissal"] = kind
                        if bowler and kind not in ("run out","retired hurt","obstructing the field","retired out"):
                            bowler_stats[bowler]["wickets"] += 1
            for batter, s in batter_stats.items():
                batting.append({"match_id":match_id,"match_date":match_date,"format_name":fmt,
                    "opponent":opponent,"venue":venue,"competition":competition or fmt,
                    "innings":inn_no,"player_name":batter,"runs":s["runs"],"balls_faced":s["balls"],
                    "fours":s["fours"],"sixes":s["sixes"],"dismissal":s["dismissal"],
                    "team":batting_team,"match_result":None})
            for bowler, s in bowler_stats.items():
                overs = s["legal_balls"] // 6 + (s["legal_balls"] % 6) / 10
                economy = (s["runs_conceded"] / (s["legal_balls"]/6)) if s["legal_balls"] else None
                bowling.append({"match_id":match_id,"match_date":match_date,"format_name":fmt,
                    "opponent":opponent,"venue":venue,"competition":competition or fmt,
                    "innings":inn_no,"player_name":bowler,"overs":overs,
                    "runs_conceded":s["runs_conceded"],"wickets":s["wickets"],"economy":economy})
        return batting, bowling
    except Exception:
        return [], []

def load_api_career():
    path = RAW_API / "career_stats.json"
    if not path.exists(): return pd.DataFrame()
    payload = json.loads(path.read_text(encoding="utf-8")).get("data", {})
    player = payload.get("name", "MS Dhoni")
    rows = []
    for section in ("batting",):
        for fmt, values in (payload.get(section) or {}).items():
            if not isinstance(values, dict): continue
            rows.append({"player_name":player,"format_name":FORMAT_MAP.get(fmt, fmt.replace("_"," ").title()),
                "matches":values.get("matches"),"innings":values.get("innings"),
                "runs":values.get("runs"),"highest_score":values.get("high_score"),
                "batting_average":values.get("average"),"strike_rate":values.get("strike_rate"),
                "centuries":values.get("hundreds"),"half_centuries":values.get("fifties"),
                "fours":values.get("fours"),"sixes":values.get("sixes"),
                "not_outs":values.get("not_outs"),"balls_faced":values.get("balls")})
    return pd.DataFrame(rows)

def transform_all():
    batting_rows, bowling_rows, rejected = [], [], []
    for path in RAW_CRICSHEET.rglob("*.json"):
        if path.name.endswith("status.json"): continue
        bat, bowl = parse_cricsheet_file(path)
        batting_rows.extend(bat); bowling_rows.extend(bowl)
    batting = pd.DataFrame(batting_rows)
    bowling = pd.DataFrame(bowling_rows)
    if not batting.empty:
        batting["player_name"] = batting["player_name"].astype(str).str.strip()
        batting = batting[batting["player_name"].str.casefold().eq("ms dhoni")].copy()
        batting["match_date"] = pd.to_datetime(batting["match_date"], errors="coerce")
        for col in ("runs","balls_faced","fours","sixes","innings"):
            batting[col] = pd.to_numeric(batting[col], errors="coerce")
        invalid = batting[batting["match_date"].isna() | batting["runs"].isna() |
                          batting["balls_faced"].isna() | (batting["runs"] < 0) |
                          (batting["balls_faced"] < 0)]
        rejected.extend(invalid.to_dict("records"))
        batting = batting.drop(invalid.index)
        batting = batting.drop_duplicates(subset=["match_id","innings","player_name"])
        batting = add_batting_metrics(batting)
    if not bowling.empty:
        bowling["player_name"] = bowling["player_name"].astype(str).str.strip()
        bowling = bowling[bowling["player_name"].str.casefold().eq("ms dhoni")].copy()
        bowling["match_date"] = pd.to_datetime(bowling["match_date"], errors="coerce")
        for col in ("overs","runs_conceded","wickets","economy"):
            bowling[col] = pd.to_numeric(bowling[col], errors="coerce")
        bowling = bowling.drop_duplicates(subset=["match_id","innings","player_name"])
    career = load_api_career()
    batting.to_csv(PROCESSED / "batting_performance.csv", index=False)
    bowling.to_csv(PROCESSED / "bowling_performance.csv", index=False)
    career.to_csv(PROCESSED / "career_statistics.csv", index=False)
    pd.DataFrame(rejected).to_csv(PROCESSED / "rejected_records.csv", index=False)
    year = (batting.assign(year=batting["match_date"].dt.year).groupby(["format_name","year"], as_index=False)
            .agg(runs=("runs","sum"), innings=("runs","size"))) if not batting.empty else pd.DataFrame()
    season = (batting[batting["format_name"].isin(["IPL","T20 League"])]
              .assign(season=batting["match_date"].dt.year).groupby("season",as_index=False)
              .agg(runs=("runs","sum"), innings=("runs","size"))) if not batting.empty else pd.DataFrame()
    year.to_csv(PROCESSED / "yearly_summary.csv", index=False)
    season.to_csv(PROCESSED / "season_summary.csv", index=False)
    quality = {"cricsheet_dhoni_batting_rows":len(batting),"cricsheet_dhoni_bowling_rows":len(bowling),
               "api_career_format_rows":len(career),"rejected_rows":len(rejected),
               "coverage_note":"Match-level totals represent only Cricsheet files actually downloaded and parsed. API career aggregates are a separate source and must not be combined as if they were complete match logs."}
    (REPORTS / "data_quality_report.json").write_text(json.dumps(quality,indent=2),encoding="utf-8")
    return {"batting":batting,"bowling":bowling,"career":career,"yearly":year,"season":season}, quality

def read_processed_frames():
    def read(name):
        p=PROCESSED/f"{name}.csv"
        return pd.read_csv(p) if p.exists() else pd.DataFrame()
    return {"batting":read("batting_performance"),"bowling":read("bowling_performance"),
            "career":read("career_statistics"),"yearly":read("yearly_summary"),"season":read("season_summary")}
