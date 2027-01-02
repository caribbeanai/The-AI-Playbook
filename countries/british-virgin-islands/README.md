# AI in the British Virgin Islands · Catch a wrong-island reminder

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/british-virgin-islands.jpg" width="300" alt="Caribbean AI Playbook, British Virgin Islands edition by Adrian Dunkley. Mourning dove on granite."/>

A scheduler sees the right appointment time in a reminder but recognises the name of a desk on a different island. A search by time alone would have missed the mistake.

## Try the exercise with invented records

```text
Directory   VG-2 = Virgin Gorda, North desk
Directory   TO-2 = Tortola, North desk
Booking     VG-2, Wednesday 10:30
Reminder    North desk, Tortola, Wednesday 10:30
```

**Prompt**

> Audit the practice reminder against the booking and directory. Return the mismatched fields and the questions for each clerk. Keep the draft unsent and omit any personal details.

## Check your answer

The desk label and time match both records. The booking code points to Virgin Gorda. The draft sends the reader to Tortola. Ask the booking clerk to confirm VG-2 and the receiving clerk to verify the island, desk and time together.

## Test the weak point

- [ ] Remove the code from the booking. The assistant must ask which North desk is intended, even if one appears first in the directory.
- [ ] Check the short text version on a phone. If the island falls off the screen, move it ahead of the generic desk name.

## Local sources

- [BVI Health Services Authority, community health directory](https://www.bvihsa.vg/services-post/community-health-services/). Compare the island and clinic columns. The codes used in the exercise are invented.
- [Caribbean AI Association proposal for British Virgin Islands](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/british-virgin-islands). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Turtle dove in the Virgin Islands culture policy](https://bvi.gov.vg/sites/default/files/final_draft_-_virgin_islands_culture_heritage_policy_strategy_-_14_feb_2023_1.pdf#page=96).

## What the December 2026 indices say about British Virgin Islands

| CAIA measure | Reading | How to interpret it |
| --- | --- | --- |
| [AI risk score](https://caribbeanaiassociation.com/ai-risk-index) | 18 on 2026-10-06 | Carried forward from October, provisional. December coverage was 2 of 9 inputs. |
| [Annual gross opportunity in services](https://caribbeanaiassociation.com/ai-opportunity-index) | US$8,171,587 | Base scenario before implementation and oversight costs. |
| Alternative scenarios | Low US$1,528,094 · High US$22,074,161 | Two sets of assumptions about the same year. |

These figures cannot predict how well the exercise above will work. The risk score measures pressure under a model. It cannot give you the probability of a specific failure. The dollar figures combine modelled revenue increases and operating savings. Look up **VGB** in the [source extract](../../research/caia-december-2026.csv) and check the [methods](../../research/indices.md) before quoting them.

**Try a second case.** [Open the CAIA companion for British Virgin Islands](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/british-virgin-islands/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Bonaire](../bonaire/README.md) · [Country directory](../README.md) · [Cayman Islands](../cayman-islands/README.md)
