"""How do developers feel about AI tools under different company AI policies?

Every percentage is a share of people who answered the questions involved.
Figures are unweighted: the public file has no weight column.
"""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).parent
DATA = ROOT / "data" / "survey_results_public.csv"
COLUMNS = ["AISelect", "AIFreq_1", "AISentiment", "AITrust", "AIUse", "WorkExp", "OrgSize", "Country"]
POLICIES = {
    "My organization provides approved AI tools and guidance for how to use them": "Approved tools + guidance",
    "Some teams actively encourage AI use, but practices vary across the organization": "Varies by team",
    "My organization expects some employees to use AI tools for certain types of work": "Expected for some work",
    "AI use is mostly optional and left up to individuals": "Optional",
    "My organization measures or evaluates AI use as part of employee or team performance": "Measured or evaluated",
}
ASSISTANT = "AI coding assistants or coding agents"


def load(path=DATA):
    df = pd.read_csv(path, usecols=COLUMNS, dtype="string", keep_default_na=False, na_values=["", "NA"])
    df["policy"] = df.AIUse.map(POLICIES)
    df["favorable"] = flag(df.AISentiment, df.AISentiment.isin(["Very favorable", "Somewhat favorable"]))
    df["trusts_many"] = flag(df.AITrust, df.AITrust.str.startswith("I trust it for many tasks"))
    # Daily = uses a coding assistant daily. Unknown if they use one but skipped the frequency question.
    selected = df.AISelect.str.split(";").map(lambda v: ASSISTANT in v, na_action="ignore")
    uses = selected.eq(True).fillna(False).astype(bool)
    known = df.AISelect.notna() & ~(uses & df.AIFreq_1.isna())
    df["daily"] = (uses & df.AIFreq_1.eq("Daily").fillna(False)).astype(float).where(known)
    df["experience"] = pd.cut(pd.to_numeric(df.WorkExp, errors="coerce"), [-1, 5, 15, 200],
                              labels=["0-5 years", "6-15 years", "16+ years"]).astype("string")
    df["company_size"] = df.OrgSize.map(size_band)
    return df


def flag(answer, condition):
    return condition.fillna(False).astype(float).where(answer.notna())


def size_band(value):
    if pd.isna(value) or value.startswith("I don"):
        return None
    if value.startswith(("Just me", "Less than 20", "20 to")):
        return "Under 100"
    return "100-999" if value.startswith(("100 to", "500 to")) else "1,000+"


def share(values):
    values = values.dropna()
    n, yes = len(values), int(values.sum())
    p = yes / n if n else float("nan")
    return {"yes": yes, "n": n, "pct": round(100 * p, 1),
            "margin": round(196 * (p * (1 - p) / n) ** 0.5, 1) if n else None}


def by_policy(df, measure):
    return {p: share(df.loc[df.policy == p, measure]) for p in POLICIES.values()}


def build(df):
    return {
        "rows": len(df),
        "favorable": by_policy(df, "favorable"),
        "daily_use": by_policy(df, "daily"),
        "favorable_among_daily": by_policy(df[df.daily == 1], "favorable"),
        "favorable_among_non_daily": by_policy(df[df.daily == 0], "favorable"),
        "trusts_many_tasks": by_policy(df, "trusts_many"),
        "favorable_within": {
            group: {str(k): by_policy(df[df[group] == k], "favorable")
                    for k in (df[group].value_counts().index[:5])}
            for group in ["experience", "company_size", "Country"]},
    }


if __name__ == "__main__":
    results = build(load())
    (ROOT / "output" / "results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    for name in ["favorable", "daily_use", "favorable_among_daily", "favorable_among_non_daily", "trusts_many_tasks"]:
        print("\n" + name)
        for policy, r in results[name].items():
            print(f"  {policy:28s}{r['pct']:5.1f}%  ({r['yes']:,} of {r['n']:,}, +/-{r['margin']})")
    print("\nfavorable: guidance vs measured, within groups")
    for group, levels in results["favorable_within"].items():
        for level, r in levels.items():
            g, m = r["Approved tools + guidance"], r["Measured or evaluated"]
            note = "  SMALL GROUP" if min(g["n"], m["n"]) < 300 else ""
            print(f"  {level[:34]:36s}{g['pct']:5.1f}% (n={g['n']})  {m['pct']:5.1f}% (n={m['n']})  gap {g['pct']-m['pct']:+.1f}{note}")
