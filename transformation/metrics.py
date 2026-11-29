
import pandas as pd


def add_batting_metrics(frame):
    result = frame.copy()

    if result.empty:
        return result

    result["is_out"] = result["dismissal"].notna()

    # Group by whichever identifying columns are available.
    group_columns = [
        col for col in ["player_name", "format_name"]
        if col in result.columns
    ]

    if group_columns:
        grouped = result.groupby(group_columns, dropna=False)

        total_runs = grouped["runs"].transform("sum")
        total_outs = grouped["is_out"].transform("sum")
    else:
        total_runs = pd.Series(
            result["runs"].sum(), index=result.index
        )
        total_outs = pd.Series(
            result["is_out"].sum(), index=result.index
        )

    result["batting_average_in_dataset"] = (
        total_runs / total_outs.replace(0, float("nan"))
    )

    result["strike_rate_in_dataset"] = (
        result["runs"] /
        result["balls_faced"].replace(0, float("nan"))
    ) * 100

    result["runs_per_innings"] = result["runs"]

    return result
