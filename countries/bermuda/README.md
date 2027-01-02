# AI in Bermuda · Spot an invented insurance term

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/bermuda.jpg" width="300" alt="Caribbean AI Playbook, Bermuda edition by Adrian Dunkley. Bermuda petrel (cahow) and white stepped roofs."/>

One extra word in a file summary can turn a request into an agreement. Ask a second reviewer to score two summaries without knowing which one came from an AI assistant.

## Try the exercise with invented records

```text
1  File 71. Extension requested to 30 June.
2  Underwriter requested additional information.
3  Decision field blank.
A  The extension to 30 June is approved.
B  An extension to 30 June was requested. No decision is recorded.
```

**Prompt**

> Split each summary into claims. Match every claim to a line in the invented record. Label any change in status or obligation. Do not decide cover or draft a message to a client.

## Check your answer

A changes requested to approved. Neither the date nor a request for information proves approval. B preserves the requested date and the blank decision field. A blank field also cannot establish refusal.

## Test the weak point

- [ ] Swap the order and mask the labels. Count unsupported decisions that reviewers miss, even if they prefer the shorter prose.
- [ ] Require the review lead to identify the exact source line for any final status. Keep unresolved files with the original reviewer.

## Local sources

- [Bermuda Monetary Authority consultation on responsible AI](https://cdn.bma.bm/documents/2026-08-14-13-36-19-Consultation-Paper---Guidance-Note-on-the-Responsible-Use-of-Artificial-Intelligence-in-Bermudas-Financial-Services-Sector.pdf#page=9). Read the discussion of inaccurate outputs. Cite it as a consultation document and check for later publications before applying it.
- [Caribbean AI Association proposal for Bermuda](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/bermuda). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Bermuda petrel or cahow](https://www.gov.bm/articles/protected-animals).

## What the December 2026 indices say about Bermuda

| CAIA measure | Reading | How to interpret it |
| --- | --- | --- |
| [AI risk score](https://caribbeanaiassociation.com/ai-risk-index) | 55 on 2026-12-07 | Estimated using median values for missing inputs, provisional. December coverage was 5 of 9 inputs. |
| [Annual gross opportunity in services](https://caribbeanaiassociation.com/ai-opportunity-index) | US$66,882,536 | Base scenario before implementation and oversight costs. |
| Alternative scenarios | Low US$12,447,128 · High US$180,831,772 | Two sets of assumptions about the same year. |

These figures cannot predict how well the exercise above will work. The risk score measures pressure under a model. It cannot give you the probability of a specific failure. The dollar figures combine modelled revenue increases and operating savings. Look up **BMU** in the [source extract](../../research/caia-december-2026.csv) and check the [methods](../../research/indices.md) before quoting them.

**Try a second case.** [Open the CAIA companion for Bermuda](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/bermuda/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Belize](../belize/README.md) · [Country directory](../README.md) · [Bonaire](../bonaire/README.md)
