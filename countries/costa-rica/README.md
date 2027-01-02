# AI in Costa Rica · Rank forest alerts by evidence

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/costa-rica.jpg" width="300" alt="Caribbean AI Playbook, Costa Rica edition by Adrian Dunkley. Three-toed sloth and broad tropical leaves."/>

*IA en Costa Rica para verificar alertas forestales*

A ranger has time for one follow-up visit. A large patch in an image has a high model score. A smaller change has a dated field observation. The queue needs to show why each alert is there.

## Try the exercise with invented records

```text
A  4 May, score 0.95. Cloud at boundary. No field visit.
B  2 May, score 0.62. Field note 5 May confirms canopy gap.
C  3 May, score 0.88. Field note 22 April says intact.
```

**Prompt**

> Build two lists, confirmed changes for follow-up and unresolved observations for review. Attach a date and a reason to each. Treat image scores as clues. Do not infer a cause or legal violation.

## Check your answer

B has the only field confirmation after the image. A needs a clearer view. The observation for C predates the alert and cannot rule out later change. A reviewer can keep B visible while requesting the missing checks for A and C.

## Test the weak point

- [ ] Replace the C note with a dated visit on 6 May reporting no gap. C now has conflicting evidence to reconcile, even though the alert score is unchanged.
- [ ] Have the ranger record the observation date, the decision and the reason for any queue change. Keep sensitive coordinates outside the assistant.

## Local sources

- [SINAC, forest monitoring and evaluation](https://sinac.go.cr/ES/manrecurfor/Paginas/monievarf.aspx). Identify which institution maintains the monitoring process and which part of your evidence needs field confirmation.
- [Caribbean AI Association proposal for Costa Rica](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/costa-rica). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Sloths in Costa Rica](https://www.visitcostarica.com/things-to-do/greatest-wildlife-spectacles).

## How to compare Costa Rica with the Caribbean cases

The [CAIA register](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/costa-rica) includes Costa Rica as a mainland comparison. The [December index extract](../../research/caia-december-2026.csv) has no score or dollar scenario for this chapter. Use the local evidence above to build a comparison. Keep the task, unit and review rule constant. Leave missing values blank.

**Try a second case.** [Open the CAIA companion for Costa Rica](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/costa-rica/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Colombia](../colombia/README.md) · [Country directory](../README.md) · [El Salvador](../el-salvador/README.md)
