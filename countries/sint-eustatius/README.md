# AI in Sint Eustatius · Check both copies of a cargo manifest

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/sint-eustatius.jpg" width="300" alt="Caribbean AI Playbook, Sint Eustatius edition by Adrian Dunkley. Lesser Antillean iguana."/>

*Vrachtgegevens op Sint Eustatius vergelijken*

A clerk on Statia has a matching container number and package count. The last two digits of the consignee code appear in reverse order. Should the assistant treat it as a typing error?

## Try the exercise with invented records

```text
Original manifest   SE-20   14 cartons   Consignee AC-108
Harbour record      SE-20   14 cartons   Consignee AC-180
Agent note          Probably a typo
```

**Prompt**

> Create an exception report. Compare shipment, quantity, unit and consignee independently. Preserve the original values. Identify the records the harbour supervisor must reconcile. Do not issue a release.

## Check your answer

SE-20 and 14 cartons match. The consignee codes differ. A guess about typing supplies no verification. Ask the manifest clerk and harbour supervisor to establish the intended consignee from the authorized record. Retain both versions until they resolve the conflict.

## Test the weak point

- [ ] Correct the consignee in a test copy, then change cartons to pallets. The quantity still reads 14. The exception should now identify a unit mismatch.
- [ ] Check that the export retains both field names, the issuer and the revision time. Record the supervisor’s resolution outside the assistant.

## Local sources

- [Public Entity Sint Eustatius, harbour](https://www.statiagovernment.com/units-directorates/directorate-of-transport/harbour). Identify the cargo function and the office from which a reviewer should obtain current instructions.
- [Caribbean AI Association proposal for Sint Eustatius](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/sint-eustatius). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Lesser Antillean iguana](https://statiapark.org/ambassador-species/).

## What the December 2026 indices say about Sint Eustatius

| CAIA measure | Reading | How to interpret it |
| --- | --- | --- |
| [AI risk score](https://caribbeanaiassociation.com/ai-risk-index) | 47 on 2026-12-07 | Estimated using median values for missing inputs, provisional. December coverage was 2 of 9 inputs. |
| [Annual gross opportunity in services](https://caribbeanaiassociation.com/ai-opportunity-index) | US$545,276 | Base scenario before implementation and oversight costs. |
| Alternative scenarios | Low US$101,495 · High US$1,474,234 | Two sets of assumptions about the same year. |

These figures cannot predict how well the exercise above will work. The risk score measures pressure under a model. It cannot give you the probability of a specific failure. The dollar figures combine modelled revenue increases and operating savings. Look up **BQ-SE** in the [source extract](../../research/caia-december-2026.csv) and check the [methods](../../research/indices.md) before quoting them.

**Try a second case.** [Open the CAIA companion for Sint Eustatius](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/sint-eustatius/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Saint-Martin (French part)](../saint-martin-french-part/README.md) · [Country directory](../README.md) · [Sint Maarten](../sint-maarten/README.md)
