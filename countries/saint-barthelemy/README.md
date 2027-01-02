# AI in Saint-Barthélemy · Account for maintenance in a water forecast

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/saint-barthelemy.jpg" width="300" alt="Caribbean AI Playbook, Saint-Barthélemy edition by Adrian Dunkley. Brown pelican with white sailing sloop."/>

*IA à Saint-Barthélemy pour vérifier une prévision de production d’eau*

A weekly forecast shows a small production margin. The maintenance plan sits in a separate file. The analyst needs to know whether including that file changes the sign of the result.

## Try the exercise with invented records

```text
Practice production   1,000 m³ a day for seven days
Practice demand       6,800 m³ for the week
Maintenance           Two days at 750 m³ each, five normal days
Storage               No data supplied
```

**Prompt**

> Calculate the weekly production margin before and after maintenance. State the units and the missing inputs for a supply assessment. Keep this a planning exercise and draft no public notice.

## Check your answer

Ordinary production is 7,000 m³, giving a margin of 200 m³. Maintenance reduces output to 6,500 m³, leaving a production gap of 300 m³. An actual supply assessment would also need storage, losses, timing and the operator’s verified production logs.

## Test the weak point

- [ ] Move one reduced day outside the week. Output becomes 6,750 m³. The remaining 50 m³ gap still warrants a check.
- [ ] Have the operator verify the dates and rates. Label each forecast with its maintenance assumptions so an older figure cannot replace a revised one unnoticed.

## Local sources

- [IEDOM, Saint-Barthélemy economic report for 2021](https://www.iedom.fr/IMG/pdf/iedom_ra_2021_saint-barthelemy.pdf#page=66). Read the historical discussion of water infrastructure. Obtain current operating data directly from the responsible service.
- [Caribbean AI Association proposal for Saint-Barthélemy](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/saint-barthelemy). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Brown pelican of Saint-Barthélemy](https://www.agencedelenvironnement.fr/upload/Depliant-FAUNE-Quelques-oiseaux-marins-de-St-Barth-684094a14d054.pdf#page=2).

## What the December 2026 indices say about Saint-Barthélemy

| CAIA measure | Reading | How to interpret it |
| --- | --- | --- |
| [AI risk score](https://caribbeanaiassociation.com/ai-risk-index) | 5 on 2026-10-06 | Carried forward from October, provisional. December coverage was 2 of 9 inputs. |
| [Annual gross opportunity in services](https://caribbeanaiassociation.com/ai-opportunity-index) | US$3,323,678 | Base scenario before implementation and oversight costs. |
| Alternative scenarios | Low US$629,541 · High US$8,956,993 | Two sets of assumptions about the same year. |

These figures cannot predict how well the exercise above will work. The risk score measures pressure under a model. It cannot give you the probability of a specific failure. The dollar figures combine modelled revenue increases and operating savings. Look up **BLM** in the [source extract](../../research/caia-december-2026.csv) and check the [methods](../../research/indices.md) before quoting them.

**Try a second case.** [Open the CAIA companion for Saint-Barthélemy](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/saint-barthelemy/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Saint Vincent and the Grenadines](../saint-vincent-and-the-grenadines/README.md) · [Country directory](../README.md) · [Saint-Martin (French part)](../saint-martin-french-part/README.md)
