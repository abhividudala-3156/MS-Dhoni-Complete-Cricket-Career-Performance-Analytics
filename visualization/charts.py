import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from config import CHARTS

def _save_bar(frame, x, y, title, filename, xlabel, ylabel):
    if frame is None or frame.empty or x not in frame or y not in frame: return False
    data=frame.dropna(subset=[x,y])
    if data.empty: return False
    plt.figure(figsize=(9,5))
    plt.bar(data[x].astype(str), data[y])
    plt.title(title); plt.xlabel(xlabel); plt.ylabel(ylabel); plt.xticks(rotation=35, ha="right")
    plt.tight_layout(); plt.savefig(CHARTS/filename, dpi=140); plt.close()
    return True

def create_charts(frames):
    career=frames.get("career")
    batting=frames.get("batting")
    yearly=frames.get("yearly")
    season=frames.get("season")
    generated=[]
    if _save_bar(career,"format_name","runs","Career runs by format","career_runs_by_format.png","Format","Runs"): generated.append("career_runs_by_format.png")
    if _save_bar(career,"format_name","batting_average","Career batting average by format","batting_average_by_format.png","Format","Average"): generated.append("batting_average_by_format.png")
    if _save_bar(yearly,"year","runs","Year-wise runs in available Cricsheet matches","yearly_runs.png","Year","Runs"): generated.append("yearly_runs.png")
    if _save_bar(season,"season","runs","Season-wise T20 league runs in available Cricsheet matches","season_runs.png","Season","Runs"): generated.append("season_runs.png")
    if _save_bar(batting,"opponent","runs","Runs by opponent (innings records)","runs_by_opponent.png","Opponent","Runs"): generated.append("runs_by_opponent.png")
    if batting is not None and not batting.empty and {"fours","sixes"}.issubset(batting.columns):
        plt.figure(figsize=(7,5)); plt.bar(["Fours","Sixes"],[batting["fours"].sum(),batting["sixes"].sum()])
        plt.title("Fours versus sixes in available match records"); plt.ylabel("Count")
        plt.tight_layout(); plt.savefig(CHARTS/"fours_vs_sixes.png",dpi=140); plt.close()
        generated.append("fours_vs_sixes.png")
    return generated
