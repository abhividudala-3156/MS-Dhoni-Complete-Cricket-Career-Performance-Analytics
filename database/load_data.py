import pandas as pd
from sqlalchemy import text

def _format_id(conn, name):
    conn.execute(text("INSERT INTO formats(format_name) VALUES (:name) ON CONFLICT (format_name) DO NOTHING"), {"name":name})
    return conn.execute(text("SELECT format_id FROM formats WHERE format_name=:name"), {"name":name}).scalar_one()

def load_frames(engine, frames):
    with engine.begin() as conn:
        conn.execute(text("INSERT INTO players(player_name,country) VALUES ('MS Dhoni','India') ON CONFLICT (player_name) DO NOTHING"))
        player_id = conn.execute(text("SELECT player_id FROM players WHERE player_name='MS Dhoni'")).scalar_one()
        career = frames.get("career", pd.DataFrame())
        for row in career.to_dict("records"):
            fmt_id = _format_id(conn, row["format_name"])
            conn.execute(text("""INSERT INTO career_statistics
                (player_id,format_id,matches,innings,runs,highest_score,batting_average,strike_rate,centuries,half_centuries,fours,sixes)
                VALUES (:pid,:fid,:matches,:innings,:runs,:highest_score,:batting_average,:strike_rate,:centuries,:half_centuries,:fours,:sixes)
                ON CONFLICT (player_id,format_id) DO UPDATE SET matches=EXCLUDED.matches, innings=EXCLUDED.innings,
                runs=EXCLUDED.runs, highest_score=EXCLUDED.highest_score, batting_average=EXCLUDED.batting_average,
                strike_rate=EXCLUDED.strike_rate, centuries=EXCLUDED.centuries, half_centuries=EXCLUDED.half_centuries,
                fours=EXCLUDED.fours, sixes=EXCLUDED.sixes"""), {"pid":player_id,"fid":fmt_id,**{k:row.get(k) for k in ["matches","innings","runs","highest_score","batting_average","strike_rate","centuries","half_centuries","fours","sixes"]}})
        batting = frames.get("batting", pd.DataFrame())
        for row in batting.to_dict("records"):
            fmt_id = _format_id(conn, row.get("format_name") or "Unknown")
            conn.execute(text("""INSERT INTO matches(match_id,match_date,format_id,opponent,venue,competition)
                VALUES (:mid,:date,:fid,:opponent,:venue,:competition) ON CONFLICT(match_id) DO UPDATE SET
                match_date=EXCLUDED.match_date,format_id=EXCLUDED.format_id,opponent=EXCLUDED.opponent,
                venue=EXCLUDED.venue,competition=EXCLUDED.competition"""),
                {"mid":str(row["match_id"]),"date":row.get("match_date"),"fid":fmt_id,
                 "opponent":row.get("opponent"),"venue":row.get("venue"),"competition":row.get("competition")})
            conn.execute(text("""INSERT INTO batting_performance(match_id,player_id,innings,runs,balls_faced,fours,sixes,dismissal)
                VALUES (:mid,:pid,:innings,:runs,:balls,:fours,:sixes,:dismissal)
                ON CONFLICT(match_id,player_id,innings) DO UPDATE SET runs=EXCLUDED.runs,
                balls_faced=EXCLUDED.balls_faced,fours=EXCLUDED.fours,sixes=EXCLUDED.sixes,dismissal=EXCLUDED.dismissal"""),
                {"mid":str(row["match_id"]),"pid":player_id,"innings":int(row["innings"]),
                 "runs":int(row["runs"]),"balls":int(row["balls_faced"]),"fours":int(row["fours"]),
                 "sixes":int(row["sixes"]),"dismissal":row.get("dismissal")})
        bowling = frames.get("bowling", pd.DataFrame())
        for row in bowling.to_dict("records"):
            fmt_id = _format_id(conn, row.get("format_name") or "Unknown")
            mid=str(row["match_id"])
            conn.execute(text("""INSERT INTO matches(match_id,match_date,format_id,opponent,venue,competition)
                VALUES (:mid,:date,:fid,:opponent,:venue,:competition) ON CONFLICT(match_id) DO NOTHING"""),
                {"mid":mid,"date":row.get("match_date"),"fid":fmt_id,"opponent":row.get("opponent"),
                 "venue":row.get("venue"),"competition":row.get("competition")})
            conn.execute(text("""INSERT INTO bowling_performance(match_id,player_id,innings,overs,runs_conceded,wickets,economy)
                VALUES (:mid,:pid,:innings,:overs,:runs,:wickets,:economy)
                ON CONFLICT(match_id,player_id,innings) DO UPDATE SET overs=EXCLUDED.overs,
                runs_conceded=EXCLUDED.runs_conceded,wickets=EXCLUDED.wickets,economy=EXCLUDED.economy"""),
                {"mid":mid,"pid":player_id,"innings":int(row["innings"]),"overs":row.get("overs"),
                 "runs":row.get("runs_conceded"),"wickets":row.get("wickets"),"economy":row.get("economy")})
