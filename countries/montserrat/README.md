# AI in Montserrat · Separate passenger notices from cargo notices

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/montserrat.jpg" width="300" alt="Caribbean AI Playbook, Montserrat edition by Adrian Dunkley. Montserrat oriole on mountain slope."/>

A trading business has boxes ready for collection at Little Bay. An assistant reads a passenger update and moves the freight collection time too. The warehouse wants the exact record that authorized the change.

## Try the exercise with invented records

```text
Closed exercise, Little Bay
08:00  Passenger desk. Passenger check-in 13:00.
08:15  Freight desk. Cargo collection 11:00.
09:00  Passenger desk. Check-in moved to 14:00.
Draft  All collections now at 14:00.
```

**Prompt**

> Make a two-row notice log for passengers and freight. Show the issuing desk, current time, superseded time and any unsupported change. Do not publish a schedule.

## Check your answer

The passenger desk moved check-in from 13:00 to 14:00. The last freight entry is still 11:00. The draft has no authority for moving cargo. Ask the freight desk to verify its entry if the exercise requires a combined notice.

## Test the weak point

- [ ] Remove the freight line. The cargo time becomes unknown. The passenger update still cannot fill that gap.
- [ ] Give the two operators separate printouts. Ask each to mark the line they control and withdraw any old copy from the practice noticeboard.

## Local sources

- [Montserrat Government, Little Bay passenger ferry tender](https://tenders.gov.ms/listings/invitation-to-tender-passenger-ferry-services-operating-from-little-bay-montserrat-647a4836-8135-4f5f-866e-fdcd3e13305b). Read the service scope. A tender can describe a proposed service without establishing a current departure.
- [Caribbean AI Association proposal for Montserrat](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/montserrat). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Montserrat oriole](https://www.visitmontserrat.com/bird-watching/).

## What the December 2026 indices say about Montserrat

| CAIA measure | Reading | How to interpret it |
| --- | --- | --- |
| [AI risk score](https://caribbeanaiassociation.com/ai-risk-index) | 95 on 2026-10-06 | Carried forward from October, provisional. December coverage was 2 of 9 inputs. |
| [Annual gross opportunity in services](https://caribbeanaiassociation.com/ai-opportunity-index) | US$363,769 | Base scenario before implementation and oversight costs. |
| Alternative scenarios | Low US$68,386 · High US$981,699 | Two sets of assumptions about the same year. |

These figures cannot predict how well the exercise above will work. The risk score measures pressure under a model. It cannot give you the probability of a specific failure. The dollar figures combine modelled revenue increases and operating savings. Look up **MSR** in the [source extract](../../research/caia-december-2026.csv) and check the [methods](../../research/indices.md) before quoting them.

**Try a second case.** [Open the CAIA companion for Montserrat](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/montserrat/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Martinique](../martinique/README.md) · [Country directory](../README.md) · [Puerto Rico](../puerto-rico/README.md)
