# AI in French Guiana · Check the return journey before rebooking

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/french-guiana.jpg" width="300" alt="Caribbean AI Playbook, French Guiana edition by Adrian Dunkley. Leatherback sea turtle on sand."/>

*IA en Guyane pour vérifier les trajets vers un rendez-vous*

The booking calendar shows a free slot in town. The visit ends before the last boat leaves, but the transfer takes longer than the time left. A confirmed slot on a screen can leave a traveller without a way home.

## Try the exercise with invented records

```text
Practice boat reaches the landing at 09:10. Return departs 12:15.
Each transfer takes 25 minutes. Allow 10 minutes before departure.
Visit lasts 45 minutes. Options are 10:00 or 11:15.
```

**Prompt**

> Draw a timeline for each option in local time. Allow both transfers. Identify a feasible option under the given assumptions and list what a human scheduler must confirm. Keep the existing slot untouched.

## Check your answer

The earliest arrival at the desk is 09:35. The traveller must be back at the landing by 12:05. The 10:00 visit ends at 10:45 and the traveller can reach the landing by 11:10. With the 11:15 visit, the traveller reaches the landing at 12:25, too late.

## Test the weak point

- [ ] Delay the outbound practice boat by 40 minutes. The earliest arrival becomes 10:15 and neither option works.
- [ ] Ask the interior service desk to verify the journey and confirm the traveller’s preference before any change. A missed connection must trigger a callback.

## Local sources

- [CHU de Guyane, centres de santé et hôpitaux de proximité](https://chu-guyane.fr/cdps-hp/accueil). Identify the receiving service and the local point of contact. Obtain transport details separately.
- [Caribbean AI Association proposal for French Guiana](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/french-guiana). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Leatherback turtle in French Guiana](https://www.guyane.developpement-durable.gouv.fr/IMG/pdf/fascicule_liste-rouge-faune-vertebree-de-guyane-2.pdf#page=10).

## What the December 2026 indices say about French Guiana

| CAIA measure | Reading | How to interpret it |
| --- | --- | --- |
| [AI risk score](https://caribbeanaiassociation.com/ai-risk-index) | 49 on 2026-12-07 | Estimated using median values for missing inputs, provisional. December coverage was 4 of 9 inputs. |
| [Annual gross opportunity in services](https://caribbeanaiassociation.com/ai-opportunity-index) | US$22,834,936 | Base scenario before implementation and oversight costs. |
| Alternative scenarios | Low US$4,301,326 · High US$61,601,594 | Two sets of assumptions about the same year. |

These figures cannot predict how well the exercise above will work. The risk score measures pressure under a model. It cannot give you the probability of a specific failure. The dollar figures combine modelled revenue increases and operating savings. Look up **GUF** in the [source extract](../../research/caia-december-2026.csv) and check the [methods](../../research/indices.md) before quoting them.

**Try a second case.** [Open the CAIA companion for French Guiana](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/french-guiana/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Dominican Republic](../dominican-republic/README.md) · [Country directory](../README.md) · [Grenada](../grenada/README.md)
