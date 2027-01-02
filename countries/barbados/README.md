# AI in Barbados · Separate a leak from a rise in demand

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/barbados.jpg" width="300" alt="Caribbean AI Playbook, Barbados edition by Adrian Dunkley. Flying fish over cresting waves."/>

A route supervisor wants to know why a weekly water forecast missed the reading. The difference matters if the next forecast takes that week as typical.

## Try the exercise with invented records

```text
Weekly forecast  840 m³
Meter reading    960 m³
Repair log       Possible leak, estimated loss 90 m³
Follow-up        No reading after repair
```

**Prompt**

> Calculate the gap between forecast and meter reading in cubic metres. Show what remains if the estimated loss is right. State what is still unknown. Leave the operating plan unchanged.

## Check your answer

The observed gap is 120 m³. Subtracting the estimated loss leaves 30 m³ unexplained. The 90 m³ estimate could be wrong, and the unexplained volume could include a reading error. The calculation alone cannot tell the team how much households used.

## Test the weak point

- [ ] Change the estimated loss to a range from 60 to 130 m³. The remaining gap runs from −10 to 60 m³, so even its direction is uncertain.
- [ ] Have the meter reader verify the dates, units and next reading. Compare the revised forecast with the ordinary forecast without changing supply.

## Local sources

- [Barbados Water Authority, frequently asked questions](https://barbadoswaterauthority.com/faq/). Distinguish a customer report from an independently measured loss. Record which one the draft relies on.
- [Caribbean AI Association proposal for Barbados](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/barbados). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Flying fish and cou-cou](https://www.visitbarbados.org/local-cuisine).

## What the December 2026 indices say about Barbados

| CAIA measure | Reading | How to interpret it |
| --- | --- | --- |
| [AI risk score](https://caribbeanaiassociation.com/ai-risk-index) | 46 on 2026-12-07 | Current, provisional. December coverage was 8 of 9 inputs. |
| [Annual gross opportunity in services](https://caribbeanaiassociation.com/ai-opportunity-index) | US$38,208,432 | Base scenario before implementation and oversight costs. |
| Alternative scenarios | Low US$7,160,399 · High US$103,172,583 | Two sets of assumptions about the same year. |

These figures cannot predict how well the exercise above will work. The risk score measures pressure under a model. It cannot give you the probability of a specific failure. The dollar figures combine modelled revenue increases and operating savings. Look up **BRB** in the [source extract](../../research/caia-december-2026.csv) and check the [methods](../../research/indices.md) before quoting them.

**Try a second case.** [Open the CAIA companion for Barbados](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/barbados/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Aruba](../aruba/README.md) · [Country directory](../README.md) · [Belize](../belize/README.md)
