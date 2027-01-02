# AI in Saint Kitts and Nevis · Stop a meter number crossing islands

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/saint-kitts-and-nevis.jpg" width="300" alt="Caribbean AI Playbook, Saint Kitts and Nevis edition by Adrian Dunkley. Brown pelican and Nevis Peak."/>

Two utility exports each contain meter 018. A spreadsheet joins the files on the meter number alone and shows one household’s usage rising sharply. The reviewer needs to check the key before interpreting the change.

## Try the exercise with invented records

```text
Saint Kitts   018   Opening 240 m³   Closing 260 m³
Nevis         018   Opening 615 m³   Closing 632 m³
Missing island 018  Correction says closing 265 m³
```

**Prompt**

> Calculate usage for each island separately from opening and closing readings. Use island and meter together as the record key. Quarantine any reading that cannot be matched unambiguously.

## Check your answer

The confirmed pairs give 20 m³ for Saint Kitts and 17 m³ for Nevis. Both keys end in 018. Matching by the nearest value would attach the correction to Saint Kitts without evidence. Leave both calculated figures marked as awaiting reconciliation.

## Test the weak point

- [ ] Ask the exercise lead to confirm the correction belongs to Saint Kitts. Only that island’s calculated usage should change, to 25 m³.
- [ ] Have each local reviewer sign off on their own extract. Preserve the leading zero when exporting and importing the identifier.

## Local sources

- [St. Kitts Water Services Department](https://water.gov.kn/). Find the meter information for St. Kitts. Obtain separate confirmation from the Nevis service before adapting any field to both islands.
- [Caribbean AI Association proposal for Saint Kitts and Nevis](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/saint-kitts-and-nevis). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Brown pelican of Saint Kitts and Nevis](https://www.gov.kn/skn-national-symbols/).

## What the December 2026 indices say about Saint Kitts and Nevis

| CAIA measure | Reading | How to interpret it |
| --- | --- | --- |
| [AI risk score](https://caribbeanaiassociation.com/ai-risk-index) | 40 on 2026-12-07 | Current, provisional. December coverage was 7 of 9 inputs. |
| [Annual gross opportunity in services](https://caribbeanaiassociation.com/ai-opportunity-index) | US$5,226,948 | Base scenario before implementation and oversight costs. |
| Alternative scenarios | Low US$977,664 · High US$14,119,129 | Two sets of assumptions about the same year. |

These figures cannot predict how well the exercise above will work. The risk score measures pressure under a model. It cannot give you the probability of a specific failure. The dollar figures combine modelled revenue increases and operating savings. Look up **KNA** in the [source extract](../../research/caia-december-2026.csv) and check the [methods](../../research/indices.md) before quoting them.

**Try a second case.** [Open the CAIA companion for Saint Kitts and Nevis](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/saint-kitts-and-nevis/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Saba](../saba/README.md) · [Country directory](../README.md) · [Saint Lucia](../saint-lucia/README.md)
