# AI in Mexico · Find which operators a visitor assistant leaves out

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/mexico.jpg" width="300" alt="Caribbean AI Playbook, Mexico edition by Adrian Dunkley. Golden eagle on prickly pear cactus."/>

*IA en México para auditar recomendaciones turísticas*

A visitor asks for all available guides in a district. The answer offers five links and describes itself as complete. Two links lead to the same business.

## Try the exercise with invented records

```text
Practice list for the district
Web booking     M1, M2, M3
Phone booking   M4, M5
Answer          M1, M2, M2, M3, X7
X7 is outside the district.
```

**Prompt**

> Match the results against the supplied reference list by ID. Report unique eligible matches, missing entries, duplicates and out-of-scope entries. Calculate coverage overall and by booking method.

## Check your answer

The answer covers three of five listed guides, or 60%. All three web-bookable guides appear. Neither phone-only guide appears. M2 occurs twice and X7 is outside the requested area. The sample exposes a gap but does not establish why it happened.

## Test the weak point

- [ ] Add a phone-only booking option to the prompt and run the same query. Check whether M4 and M5 appear without invented contact information.
- [ ] Have a tourism officer verify the list’s date and scope. Describe coverage against that list only. A register alone cannot establish who has space today.

## Local sources

- [Secretaría de Turismo, Registro Nacional de Turismo](https://rnt-consulta.sectur.gob.mx/). Inspect the public search fields. Note which name variations could cause one operator to appear twice.
- [Caribbean AI Association proposal for Mexico](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/mexico). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Golden eagle and nopal](https://www.gob.mx/semarnat/es/articulos/el-aguila-real-en-nuestro-escudo-nacional?idiom=es).

## How to compare Mexico with the Caribbean cases

The [CAIA register](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/mexico) includes Mexico as a mainland comparison. The [December index extract](../../research/caia-december-2026.csv) has no score or dollar scenario for this chapter. Use the local evidence above to build a comparison. Keep the task, unit and review rule constant. Leave missing values blank.

**Try a second case.** [Open the CAIA companion for Mexico](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/mexico/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Honduras](../honduras/README.md) · [Country directory](../README.md) · [Nicaragua](../nicaragua/README.md)
