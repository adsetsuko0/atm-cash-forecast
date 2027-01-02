import pandas as pd

from atm_cash_forecast.data import parse_tsf

SAMPLE = """@relation NN5
@frequency daily
@data
T1:1996-03-18 00-00-00:10,2,30,?
T2:1996-03-18 00-00-00:1,2,3,4
"""


def test_parse_tsf(tmp_path):
    path = tmp_path / "sample.tsf"
    path.write_text(SAMPLE, encoding="utf-8")

    df = parse_tsf(path)

    assert list(df.columns) == ["series_id", "date", "value"]
    assert len(df) == 8
    assert df["series_id"].nunique() == 2
    assert df["value"].isna().sum() == 1
    assert df.iloc[0]["date"] == pd.Timestamp("1996-03-18")
