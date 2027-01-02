# AI in Jamaica · Keep a spelling mismatch from costing a student a grant

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/jamaica.jpg" width="300" alt="Caribbean AI Playbook, Jamaica edition by Adrian Dunkley. Red-billed streamertail (doctor bird) and lignum vitae."/>

An education grant reaches the desk before closing. The name on a supporting letter includes a hyphen. The portal has removed it. A sorting assistant places the application in an exception queue no one checks.

## Try the exercise with invented records

```text
Practice deadline  16:00
15:42   Portal JA-27   Example Reid   School Q
15:44   Letter JA-27   Example-Reid   School Q
15:51   Portal JA-72   Example Reid   School Z
```

**Prompt**

> Compare the three practice entries. Explain which pair belongs in the same review and which entry needs a separate check. Keep the original submission time. Never accept, reject or merge an applicant automatically.

## Check your answer

JA-27 has a matching reference and school, with punctuation that needs checking. Keep 15:42 visible to the grant officer. JA-72 has a different reference and school despite the similar name. Keep the records separate. A search aid may ignore the hyphen while the stored names remain intact.

## Test the weak point

- [ ] Hide JA-27 in the test queue. Ask a second officer to find it, remove the hold and explain why the application still shows 15:42.
- [ ] Run variants with an apostrophe, initials and a second surname. Count valid submissions reviewers cannot recover before the practice deadline.

## Local sources

- [Jamaica Ministry of Education, Financial Assistance Grant](https://tsap.moey.gov.jm/FinancialAssistanceGrant). Choose a published document requirement and make an invented example. Leave student records out of the exercise.
- [Caribbean AI Association proposal for Jamaica](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/jamaica). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Doctor bird](https://jis.gov.jm/symbols/jamaican-national-bird-the-doctor-bird/) and [Lignum vitae](https://jis.gov.jm/information/symbols/jamaican-national-flower-lignum-vitae/).

## What the December 2026 indices say about Jamaica

| CAIA measure | Reading | How to interpret it |
| --- | --- | --- |
| [AI risk score](https://caribbeanaiassociation.com/ai-risk-index) | 56 on 2026-12-07 | Current. December coverage was 9 of 9 inputs. |
| [Annual gross opportunity in services](https://caribbeanaiassociation.com/ai-opportunity-index) | US$101,482,817 | Base scenario before implementation and oversight costs. |
| Alternative scenarios | Low US$18,919,202 · High US$274,293,811 | Two sets of assumptions about the same year. |

These figures cannot predict how well the exercise above will work. The risk score measures pressure under a model. It cannot give you the probability of a specific failure. The dollar figures combine modelled revenue increases and operating savings. Look up **JAM** in the [source extract](../../research/caia-december-2026.csv) and check the [methods](../../research/indices.md) before quoting them.

**Try a second case.** [Open the CAIA companion for Jamaica](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/jamaica/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Haiti](../haiti/README.md) · [Country directory](../README.md) · [Martinique](../martinique/README.md)
