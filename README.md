# Red Light: Let's check your claims!

**Are health and beauty ads in India backed by science?**
Developed a small framework that scores the marketing claims for supplements, nutraceuticals and skincare. Each claim is rated on how strong the promise is, how good the scientific evidence is, and whether it may break Indian advertising rules.

Built by **Aarya Moharana**, Final year B.Tech Biotechnology student. This project combines a biotech with marketing: reading the science behind what the product says it does and rewriting the claim so it stays honest and persuasive.

🔗 **Live scorecard:** https://aaryamrna21.github.io/biotech-claims-check/

![Risk chart](docs/risk_chart.png)

## Why this matters
- India's supplement and D2C beauty market is growing fast, and many products are sold on bold claims like "clinically proven", "boosts immunity" or "melts fat".
- ASCI and FSSAI have been flagging misleading health claims more often.
- Brands need people who understand **both** the science and the messaging.

## How it works
1. **Collect** claims from product pages and ads → `data/claims_sample.csv`
2. **Score** each claim on three points (see [RUBRIC.md](RUBRIC.md)):
   - Claim strength (C, 1–3)
   - Evidence level (E, 0–3), checked against PubMed
   - Regulatory flag (R, 0–2), checked against ASCI and FSSAI
3. **Compute** `Risk = C × (3 − E) + 2 × R` and sort the claims into Low, Medium and High
4. **Recommend** safer rewrites for the high-risk claims

## Example rewrites
| Risky claim | Why it's risky | Safer, still persuasive |
|---|---|---|
| "Cures anxiety" | Disease-cure claim for a supplement | "Helps you manage everyday stress*" |
| "Melts belly fat" | No evidence; exaggerated | "Part of your daily wellness routine" |
| "Clinically proven to reduce pores" | No study cited | "Visibly refines the look of pores in a 4-week user trial (n=XX)" (only if such a trial exists) |

## Run it
```bash
pip install pandas matplotlib
python scripts/score.py            # uses data/claims_sample.csv
```
This creates `docs/claims_scored.csv` and `docs/risk_chart.png`.

## Status and roadmap
- [x] Scoring rubric and script
- [x] Sample dataset (12 anonymised, illustrative claims)
- [ ] Replace with 50+ real claims from Indian brands, each with sources
- [ ] Evidence notes with PubMed links for every claim
- [ ] Module 2: "AI Shelf Share", which tracks the brands that ChatGPT, Gemini and Claude recommend

> **Note:** the current dataset is illustrative. Brand names are anonymised and the evidence scores are first estimates that still need checking against the literature. Nothing here is medical or legal advice.
