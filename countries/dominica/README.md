# AI in Dominica · Reconcile a crop loss with a field visit

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/dominica.jpg" width="300" alt="Caribbean AI Playbook, Dominica edition by Adrian Dunkley. Imperial amazon parrot (Sisserou) and rainforest."/>

A farm’s canopy still looks green from above. On the ground, the farmer and an extension officer have counted damaged stems. The recovery desk needs to know which observation can support a loss estimate.

## Try the exercise with invented records

```text
Plot D  Image 8 August, canopy appears intact.
Plot D  Visit 10 August, 18 of 60 stems damaged, joint count.
Plot E  Farmer reports damage. Visit pending. No count.
```

**Prompt**

> Summarize the evidence by plot. Distinguish canopy appearance, reported damage and jointly counted losses. Show the denominator for any percentage. Do not make a compensation decision.

## Check your answer

Plot D has an observed damaged share of 18 ÷ 60 = 30% of inspected stems. The image describes a different feature. Plot E has a report awaiting a visit. Its missing count cannot enter a regional average as zero.

## Test the weak point

- [ ] Change the D note to 18 damaged stems with the total missing. Remove the percentage while preserving the count.
- [ ] Have the extension officer confirm the plot boundary and let the farmer correct the observation. Track every verified loss that the draft omitted.

## Local sources

- [Dominica’s agricultural recovery project](https://agriculture.gov.dm/images/documents/basic_project_data.pdf#page=2). Read the damage assessment context. Identify which unit of loss the field team would need for the crop under review.
- [Caribbean AI Association proposal for Dominica](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/dominica). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Sisserou parrot](https://dominica.gov.dm/about-dominica/national-symbols/national-bird).

## What the December 2026 indices say about Dominica

| CAIA measure | Reading | How to interpret it |
| --- | --- | --- |
| [AI risk score](https://caribbeanaiassociation.com/ai-risk-index) | 50 on 2026-12-07 | Current, provisional. December coverage was 7 of 9 inputs. |
| [Annual gross opportunity in services](https://caribbeanaiassociation.com/ai-opportunity-index) | US$2,893,213 | Base scenario before implementation and oversight costs. |
| Alternative scenarios | Low US$540,413 · High US$7,817,184 | Two sets of assumptions about the same year. |

These figures cannot predict how well the exercise above will work. The risk score measures pressure under a model. It cannot give you the probability of a specific failure. The dollar figures combine modelled revenue increases and operating savings. Look up **DMA** in the [source extract](../../research/caia-december-2026.csv) and check the [methods](../../research/indices.md) before quoting them.

**Try a second case.** [Open the CAIA companion for Dominica](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/dominica/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Curaçao](../curacao/README.md) · [Country directory](../README.md) · [Dominican Republic](../dominican-republic/README.md)
