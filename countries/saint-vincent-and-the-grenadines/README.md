# AI in Saint Vincent and the Grenadines · Test whether a clinic slot is reachable

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/saint-vincent-and-the-grenadines.jpg" width="300" alt="Caribbean AI Playbook, Saint Vincent and the Grenadines edition by Adrian Dunkley. Saint Vincent parrot with golden chest and breadfruit."/>

A family travelling from Bequia can see an open appointment in Kingstown. A booking assistant checks only the start of the visit. The return connection is the tighter constraint.

## Try the exercise with invented records

```text
Arrival in Kingstown 09:20. Return leaves 13:00.
Allow 25 minutes each way between landing and desk.
Allow 15 minutes before return departure.
Visit duration 50 minutes. Slots 09:30, 10:30, 12:00.
```

**Prompt**

> Find the earliest reachable start and latest possible finish using the invented ferry timetable. Test each option. Leave all bookings unchanged and identify which details a clerk must verify.

## Check your answer

The earliest start is 09:45. The visit must finish by 12:20 to leave 25 minutes for the transfer and 15 for boarding. At 10:30 the visit ends at 11:20. The 09:30 slot starts too early and the 12:00 slot finishes too late.

## Test the weak point

- [ ] Move the return departure to 11:45. The last possible finish becomes 11:05, so no listed slot works.
- [ ] Have the clerk confirm the real operator schedule, accessibility needs and traveller preference before proposing a change. Preserve a callback route if travel fails.

## Local sources

- [National Parks Authority, Port Elizabeth and Kingstown reference](https://nationalparks.gov.vc/nationalparks/images/brochures/Cruising_SVG.pdf#page=46). Trace the ports in the guide. Consult the operator separately for current times.
- [Caribbean AI Association proposal for Saint Vincent and the Grenadines](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/saint-vincent-and-the-grenadines). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Saint Vincent parrot](https://foreign.gov.vc/foreign/index.php/the-national-bird).

## What the December 2026 indices say about Saint Vincent and the Grenadines

| CAIA measure | Reading | How to interpret it |
| --- | --- | --- |
| [AI risk score](https://caribbeanaiassociation.com/ai-risk-index) | 55 on 2026-12-07 | Current. December coverage was 9 of 9 inputs. |
| [Annual gross opportunity in services](https://caribbeanaiassociation.com/ai-opportunity-index) | US$5,525,773 | Base scenario before implementation and oversight costs. |
| Alternative scenarios | Low US$1,033,759 · High US$14,925,786 | Two sets of assumptions about the same year. |

These figures cannot predict how well the exercise above will work. The risk score measures pressure under a model. It cannot give you the probability of a specific failure. The dollar figures combine modelled revenue increases and operating savings. Look up **VCT** in the [source extract](../../research/caia-december-2026.csv) and check the [methods](../../research/indices.md) before quoting them.

**Try a second case.** [Open the CAIA companion for Saint Vincent and the Grenadines](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/saint-vincent-and-the-grenadines/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Saint Lucia](../saint-lucia/README.md) · [Country directory](../README.md) · [Saint-Barthélemy](../saint-barthelemy/README.md)
