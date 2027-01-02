# How to read the Caribbean AI Risk and Opportunity Indices

**Adrian Dunkley** · [Research lessons](README.md) · [Data](caia-december-2026.csv) · [Notebook](index-lab.ipynb)

An airport operator sees **95** beside Anguilla in the December 2026 risk table. A colleague reads it as a 95% chance that a new booking assistant will fail. Before that number reaches the board, open the [score record](https://caribbeanaiassociation.com/ai-risk-index/map/scores.json) and find code `AIA`. The score comes from October. Only two of the nine inputs were available in the December calculation. Neither input measured the assistant.

The operator needs a different piece of evidence. Give the assistant a same-day excursion and an overnight stay on the same date. Can it keep those bookings separate? A mistake changes how many rooms the operator expects to sell. The [Anguilla consultation paper](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/anguilla) proposes a related test of visitor statistics. The booking example here is fictional.

## What the risk score measures

The Caribbean AI Association (CAIA) combines indicators of where disruption could occur with indicators of capacity to absorb it. The [December method](https://caribbeanaiassociation.com/ai-risk-index/map/) groups employment and services, cyber capacity and connectivity, and social media reach on the exposure side. It uses digital government and economic indicators on the other side. A higher value indicates more pressure under that model. A specific product, office or household can face quite different risks.

The [December release](https://caribbeanaiassociation.com/ai-risk-index) includes three kinds of score. You can reproduce the counts in the [notebook](index-lab.ipynb).

| Status in the file | Entries | How to report the figure |
| --- | ---: | --- |
| `current` | 16 | CAIA had at least seven inputs and coverage across all five groups. Six of these entries still lacked at least one input. |
| `carried-forward` | 14 | Cite the October score date. The field `available` describes the December inputs, so it cannot tell you how CAIA calculated the earlier score. |
| `estimate` | 5 | The calculation fills gaps with medians from sovereign states. Name the missing inputs before making a local recommendation. |

For example, the scores for Barbados and Saint Lucia are both 46. Barbados had eight available inputs and Saint Lucia had nine. Look for the missing field in the [source data](https://caribbeanaiassociation.com/ai-risk-index/map/). Ask the local team whether it has a more recent observation. CAIA also changed the method between October and December. A difference between editions alone cannot establish a change in conditions.

## What the dollar figure measures

The [Opportunity Index](https://caribbeanaiassociation.com/ai-opportunity-index) estimates two annual amounts in current US dollars. One is additional revenue. The other is a reduction in operating costs. CAIA models both across a share of services activity. The calculation leaves out deployment and oversight costs. It cannot tell a firm what it will earn or a treasury what it will collect.

The [technical note, sections 1 and 2](https://caribbeanaiassociation.com/ai-opportunity-index/methodology/) defines these assumptions. The final column sums the 35 entries in the [teaching extract](caia-december-2026.csv).

| Scenario | Adoption | Revenue increase | Cost reduction | Annual gross opportunity |
| --- | ---: | ---: | ---: | ---: |
| Low | 10% | 1.5% | 1.5% | US$453,491,320 |
| Base | 25% | 3.5% | 3% | US$2,426,522,705 |
| High | 40% | 6% | 5% | US$6,555,562,471 |

These are alternative assumptions about the same activity. Do not add the rows. No probability attaches to any of them.

### Rebuild the Jamaica estimate

Use the row marked `JAM`. CAIA uses [2025 GDP](https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=JAM), the [2025 services share](https://data.worldbank.org/indicator/NV.SRV.TOTL.ZS?locations=JAM) and [2024 internet use](https://data.worldbank.org/indicator/IT.NET.USER.ZS?locations=JAM). The linked series may receive revisions. The CSV retains the values in the CAIA release.

1. Multiply GDP by the services share. The result is approximately US$13.59 billion. For the base case, apply the 25% adoption assumption.
2. Assign 45% of that activity to the revenue calculation. Multiply by the internet-use fraction and the assumed 3.5% revenue increase. Round to US$48,207,662.
3. Assign the other 55% to cost savings. Here the model gives digital access less weight. Multiply by `(0.5 + 0.5 × internet-use fraction)`, then by 3%. Round to US$53,275,155.
4. Add the two rounded amounts to get US$101,482,817. The dollar precision lets you check the arithmetic. It says nothing about the precision of the underlying assumptions.

The 45% and 55% split is a modelling choice. A guesthouse with an empty room and a queue of unresolved enquiries needs to measure how many enquiries become paid stays. A guesthouse at full capacity may care more about the time staff spend rearranging reservations. Neither should apply the national figure to its own turnover.

### Look for the substitute value

CAIA used the median services share of 24 jurisdictions for 11 others. In the notebook, lower that substitute by five percentage points and leave everything else fixed. The base figure falls by about 0.49% regionally and 7.41% in Anguilla. The small regional difference hides a much larger local one. This is an exercise in sensitivity, separate from the published scenarios.

Check the input years too. Cuba's GDP figure in this edition comes from 2020. Some entries use an internet report labelled *Digital 2027* issued in late 2026. For Bonaire, Saba and Sint Eustatius, CAIA used frequent internet use among people aged 15 and over as a substitute for overall reach. The [country annex](https://caribbeanaiassociation.com/ai-opportunity-index/methodology/) explains the source differences and currency conversions.

## Write a defensible recommendation

Try this with a colleague. One of you is a finance director. The other runs guest services. You have ten minutes to decide whether to fund a test of booking replies.

> Find our row in the dated CAIA extract. Name the source year most likely to affect our interpretation. Then propose one assumption we can check using our own enquiry log. Explain what the log cannot tell us. Leave the funding decision to us.

**A useful answer** identifies a local measure such as accepted reservations per eligible enquiry, the staff minutes spent correcting each reply and a way to check whether the customer later cancelled. A national estimate alone cannot establish demand for that property. If no one records corrections, start by collecting them before buying another tool.

- [ ] Keep the score date, observation count and status beside any risk figure.
- [ ] State the scenario, currency, time period and excluded costs.
- [ ] Check the services share and internet definition before comparing jurisdictions.
- [ ] Give the local owner a specific observation that would change your recommendation.

## Reproduce the checks

Run `python research/verify_indices.py` from the repository root with Python 3.9 or later. It uses only the standard library. It checks all 105 gross totals, coverage, median substitution, date and score metadata. It neither recomputes the risk scores nor audits the original national surveys.

| CSV fields | Meaning |
| --- | --- |
| `slug`, `code`, `territory` | Framework folder, CAIA index code and display name. The two Saint Martins have separate records. |
| `risk_score`, `status`, `score_date`, `available` | Published score, calculation status, effective date and available December inputs out of nine. Fewer than nine means provisional. |
| `gdp_usd`, `gdp_year` | Nominal GDP in current US dollars and economic reference year. |
| `services_pct`, `services_year` | Percentage of GDP in services. The string `median` flags a replacement value. |
| `internet_pct`, `internet_edition` | Online reach as a percentage, with survey year or report edition. |
| `low_usd`, `base_usd`, `high_usd` | Alternative estimates of annual gross opportunity in US dollars. |
| Fields ending in `_source` | Input links recorded by CAIA. For the median, consult the method. |
| `compilation_author`, `source` | Credit for this teaching extract and for the original research. |

CAIA’s [framework register](https://github.com/adriandunkley/Caribbean-AI-Association/blob/main/data/jurisdictions.csv) also lists nine mainland comparisons. These indices contain no scores for those entries. Leave them outside the calculation. A missing value does not mean zero.

[Next lesson · Run a comparison](pilot.md)
