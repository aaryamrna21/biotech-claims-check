"""Score health/beauty marketing claims for scientific and regulatory risk.

Usage:  python scripts/score.py [path/to/claims.csv]
Writes: docs/claims_scored.csv and docs/risk_chart.png
"""
import sys
from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
src = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "claims_sample.csv"
out_dir = ROOT / "docs"
out_dir.mkdir(exist_ok=True)

df = pd.read_csv(src)
df["risk_score"] = df.claim_strength * (3 - df.evidence_level) + 2 * df.regulatory_flag
df["risk_band"] = pd.cut(df.risk_score, bins=[-1, 3, 7, 13], labels=["Low", "Medium", "High"])
df = df.sort_values("risk_score", ascending=False)
df.to_csv(out_dir / "claims_scored.csv", index=False)

colors = {"Low": "#2e7d32", "Medium": "#f9a825", "High": "#c62828"}
fig, ax = plt.subplots(figsize=(9, 0.45 * len(df) + 1))
labels = df.brand + " - " + df.claim_text.str.slice(0, 40)
ax.barh(labels, df.risk_score, color=df.risk_band.astype(str).map(colors))
ax.invert_yaxis()
ax.set_xlim(0, 13)
ax.set_xlabel("Risk score (0-13)")
ax.set_title("Marketing claim risk scorecard")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig(out_dir / "risk_chart.png", dpi=150)

print(df.risk_band.value_counts().to_string())
print(f"Saved {out_dir/'claims_scored.csv'} and {out_dir/'risk_chart.png'}")
