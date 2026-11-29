import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

from config import BASE_DIR
from extraction.cricket_api import extract_api
from extraction.cricsheet import extract_cricsheet
from transformation.cleaning import transform_all
from database.connection import get_engine
from database.schema import create_schema
from database.load_data import load_frames
from visualization.charts import create_charts
from utils import write_json

def main():
    parser = argparse.ArgumentParser(description="MS Dhoni cricket career ETL")
    parser.add_argument("--stage", choices=["all", "extract", "transform", "load"], default="all")
    args = parser.parse_args()
    report = {"started_utc": datetime.now(timezone.utc).isoformat(), "stages": {}}

    if args.stage in ("all", "extract"):
        api_status = extract_api()
        cricsheet_status = extract_cricsheet()
        report["stages"]["api"] = api_status
        report["stages"]["cricsheet"] = cricsheet_status
        if args.stage == "extract":
            write_json(BASE_DIR / "outputs/reports/pipeline_summary.json", report)
            print(json.dumps(report, indent=2))
            return

    if args.stage in ("all", "transform"):
        frames, transform_report = transform_all()
        report["stages"]["transformation"] = transform_report
        if args.stage == "transform":
            write_json(BASE_DIR / "outputs/reports/pipeline_summary.json", report)
            print(json.dumps(report, indent=2))
            return
    else:
        from transformation.cleaning import read_processed_frames
        frames = read_processed_frames()

    if args.stage in ("all", "load"):
        try:
            engine = get_engine()
            create_schema(engine)
            load_frames(engine, frames)
            report["stages"]["database"] = {"status": "success"}
            with engine.connect() as conn:
                from sqlalchemy import text
                results = conn.execute(text("SELECT COUNT(*) FROM batting_performance")).scalar_one()
            report["stages"]["database"]["batting_rows_after_load"] = results
        except Exception as exc:
            report["stages"]["database"] = {"status": "skipped_or_failed", "reason": str(exc)}
            print(f"Database step could not complete: {exc}")

    if args.stage == "all":
        create_charts(frames)
    report["finished_utc"] = datetime.now(timezone.utc).isoformat()
    write_json(BASE_DIR / "outputs/reports/pipeline_summary.json", report)
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
