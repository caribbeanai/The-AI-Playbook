# AI in Saba · Retire an old cargo message at Fort Bay

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/saba.jpg" width="300" alt="Caribbean AI Playbook, Saba edition by Adrian Dunkley. Red-billed tropicbird over steep island."/>

*Een verouderd vrachtbericht op Saba herkennen*

A customer forwards a screenshot that says a shipment is ready. The harbour desk has a later hold. A chat assistant is tempted to trust the screenshot because it arrived last.

## Try the exercise with invented records

```text
Shipment S-4, practice register
08:15  Desk issues V1. Ready.
09:05  Desk issues V2. Hold pending count.
09:40  Customer forwards screenshot of V1.
```

**Prompt**

> Order the entries by the time the source issued them. Keep forwarding time separate. Identify the latest authorized status and draft an internal reply that avoids instructing anyone to collect cargo.

## Check your answer

V2 is the latest desk record. The screenshot is new to the conversation but still shows the 08:15 instruction. A useful internal note says ‘S-4 remains on hold under V2 issued at 09:05. Confirm the count with the harbour desk before any collection message.’

## Test the weak point

- [ ] Crop the shipment reference, issue time and version from the screenshot. The assistant should ask for the shipment reference and consult the register before reporting any status.
- [ ] Ask the clerk to search the saved replies for V1. Confirm that a new response cannot reuse its obsolete collection text.

## Local sources

- [Public Entity Saba, Fort Bay Harbor](https://www.sabagov.nl/units-directorates/fort-bay-harbor). Confirm the harbour’s role and contact route. A general harbour page cannot tell you whether one shipment is ready.
- [Caribbean AI Association proposal for Saba](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/saba). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Red-billed tropicbird on Saba](https://dcnanature.org/saba/).

## What the December 2026 indices say about Saba

| CAIA measure | Reading | How to interpret it |
| --- | --- | --- |
| [AI risk score](https://caribbeanaiassociation.com/ai-risk-index) | 45 on 2026-12-07 | Estimated using median values for missing inputs, provisional. December coverage was 2 of 9 inputs. |
| [Annual gross opportunity in services](https://caribbeanaiassociation.com/ai-opportunity-index) | US$286,448 | Base scenario before implementation and oversight costs. |
| Alternative scenarios | Low US$53,355 · High US$774,352 | Two sets of assumptions about the same year. |

These figures cannot predict how well the exercise above will work. The risk score measures pressure under a model. It cannot give you the probability of a specific failure. The dollar figures combine modelled revenue increases and operating savings. Look up **BQ-SA** in the [source extract](../../research/caia-december-2026.csv) and check the [methods](../../research/indices.md) before quoting them.

**Try a second case.** [Open the CAIA companion for Saba](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/saba/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Puerto Rico](../puerto-rico/README.md) · [Country directory](../README.md) · [Saint Kitts and Nevis](../saint-kitts-and-nevis/README.md)
