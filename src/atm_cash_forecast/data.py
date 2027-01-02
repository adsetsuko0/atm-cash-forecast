from pathlib import Path

import numpy as np
import pandas as pd


def parse_tsf(path: str | Path) -> pd.DataFrame:
    """Read a daily TSF file into a long DataFrame."""
    rows = []
    in_data = False

    with open(path, encoding="utf-8") as file:
        for raw in file:
            line = raw.strip()

            if not line or line.startswith("#"):
                continue

            if line.lower().startswith("@data"):
                in_data = True
                continue

            if not in_data:
                continue

            name, start, values = line.split(":", 2)

            start_date = pd.to_datetime(
                start,
                format="%Y-%m-%d %H-%M-%S",
            )

            numbers = [
                np.nan if value == "?" else float(value) for value in values.split(",")
            ]

            dates = pd.date_range(
                start=start_date,
                periods=len(numbers),
                freq="D",
            )

            rows.append(
                pd.DataFrame(
                    {
                        "series_id": name,
                        "date": dates,
                        "value": numbers,
                    }
                )
            )

    if not rows:
        raise ValueError("No data found in TSF file.")

    return pd.concat(rows, ignore_index=True)
