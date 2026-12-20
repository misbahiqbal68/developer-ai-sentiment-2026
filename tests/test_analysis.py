"""Check the analysis against figures Stack Overflow publishes."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT))
import analysis


@pytest.fixture(scope="session")
def df():
    return analysis.load()


def test_row_count(df):
    assert len(df) == 30_903


@pytest.mark.parametrize("column, answered, expected", [
    ("AISentiment", 14_428, {"Very favorable": 4_564, "Somewhat favorable": 4_385, "Very unfavorable": 994}),
    ("AITrust", 14_304, {"I trust it when I can easily verify the output": 6_872}),
    ("AIUse", 13_167, {
        "AI use is mostly optional and left up to individuals": 3_915,
        "My organization provides approved AI tools and guidance for how to use them": 3_154,
        "My organization measures or evaluates AI use as part of employee or team performance": 1_344}),
])
def test_matches_published_counts(df, column, answered, expected):
    counts = df[column].value_counts()
    assert counts.sum() == answered
    assert {k: counts[k] for k in expected} == expected


def test_published_favorable_share(df):
    assert round(analysis.share(df.favorable)["pct"]) == 62


def test_daily_users_match_published_count(df):
    assert (df.AIFreq_1 == "Daily").sum() == 8_403


def test_saved_results_are_current(df):
    saved = json.loads((ROOT / "output" / "results.json").read_text(encoding="utf-8"))
    assert saved == json.loads(json.dumps(analysis.build(df)))
