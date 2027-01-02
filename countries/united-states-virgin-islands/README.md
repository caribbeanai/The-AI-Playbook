# AI in the US Virgin Islands · Catch a stale ferry time before it reaches a passenger

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/united-states-virgin-islands.jpg" width="300" alt="Caribbean AI Playbook, US Virgin Islands edition by Adrian Dunkley. Yellow-breasted bananaquit and sugar mill."/>

A passenger checks a phone, then reads a different departure on a terminal board. The website team says the correction is live. The terminal team has yet to see it.

## Try the exercise with invented records

```text
Fictional exercise. St. Thomas to St. John.
10:00  Operator V3 changes outbound 14:00 to 14:30.
10:04  Website V3 shows 14:30.
10:08  Terminal board V2 shows 14:00.
Return service has its own notice.
```

**Prompt**

> Compare each practice channel with the operator’s latest revision. Give the route, direction, current version and unresolved mismatch. Do not infer a change to the return service.

## Check your answer

The website reflects V3. The board still shows the previous time eight minutes after the change. No record here confirms the return time. Ask the terminal desk to verify the physical display and report the revision it sees.

## Test the weak point

- [ ] Record a board correction at 10:12. The final channel now trails the operator by 12 minutes and the website by eight minutes.
- [ ] Ask staff to check the direction on the corrected board. A reverse journey with the same time still fails the exercise.

## Local sources

- [Virgin Islands Port Authority, inter-island schedules](https://www.viport.com/schedules-ferrycargoschedules). Compare the route headings and operator information. The times above are invented for the drill.
- [Caribbean AI Association proposal for US Virgin Islands](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/united-states-virgin-islands). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Bananaquit in the St. Croix bird inventory](https://planning.nps.gov/showFile.cfm?projectID=16848&sfid=48048#page=2).

## What the December 2026 indices say about US Virgin Islands

| CAIA measure | Reading | How to interpret it |
| --- | --- | --- |
| [AI risk score](https://caribbeanaiassociation.com/ai-risk-index) | 5 on 2026-10-06 | Carried forward from October, provisional. December coverage was 4 of 9 inputs. |
| [Annual gross opportunity in services](https://caribbeanaiassociation.com/ai-opportunity-index) | US$19,393,041 | Base scenario before implementation and oversight costs. |
| Alternative scenarios | Low US$3,636,964 · High US$52,359,160 | Two sets of assumptions about the same year. |

These figures cannot predict how well the exercise above will work. The risk score measures pressure under a model. It cannot give you the probability of a specific failure. The dollar figures combine modelled revenue increases and operating savings. Look up **VIR** in the [source extract](../../research/caia-december-2026.csv) and check the [methods](../../research/indices.md) before quoting them.

**Try a second case.** [Open the CAIA companion for US Virgin Islands](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/united-states-virgin-islands/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Turks and Caicos Islands](../turks-and-caicos-islands/README.md) · [Country directory](../README.md) · [Anguilla](../anguilla/README.md)
