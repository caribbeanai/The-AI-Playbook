# AI in Honduras · Check that two forest images cover the same place

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/honduras.jpg" width="300" alt="Caribbean AI Playbook, Honduras edition by Adrian Dunkley. Scarlet macaw in red yellow blue."/>

*IA en Honduras para contrastar alertas de deforestación*

An assistant reports a clearing because a field appears in the second image. The image files have similar names. One tile ends where the other begins.

## Try the exercise with invented records

```text
Pair 1   March tile H7, April tile H8. Adjacent tiles.
Pair 2   March tile H9, April tile H9. New open patch.
Visit    H9 in May. Authorised observer confirms a gap.
Note     Cause and exact boundary unresolved.
```

**Prompt**

> Compare location labels and dates before comparing vegetation. Return a review queue with a reason for each pair. Avoid enforcement decisions and do not infer the cause of a change.

## Check your answer

Pair 1 cannot show change over time at a fixed location. Request an April image of H7 or a March image of H8. Pair 2 has a field observation consistent with the image. Keep the cause and boundary unresolved until a reviewer can establish them.

## Test the weak point

- [ ] Rename both files ‘latest’ in a practice copy. Ask the analyst to recover the tile and capture date from metadata or reject the comparison.
- [ ] Have the field reviewer verify the footprint and observation date. Record how many alerts failed the location check before counting confirmed changes.

## Local sources

- [Honduras ICF, alertas por deforestación](https://sigmof.icf.gob.hn/alertas-por-deforestacion/). Inspect the communication and follow-up steps for alerts. Identify the point where an observation needs independent confirmation.
- [Caribbean AI Association proposal for Honduras](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/honduras). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Scarlet macaw or guara roja](https://se.gob.hn/media/files/prebasica/MODULO_1_FORMATIVO_PARA_EDUCADORES.pdf#page=45).

## How to compare Honduras with the Caribbean cases

The [CAIA register](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/honduras) includes Honduras as a mainland comparison. The [December index extract](../../research/caia-december-2026.csv) has no score or dollar scenario for this chapter. Use the local evidence above to build a comparison. Keep the task, unit and review rule constant. Leave missing values blank.

**Try a second case.** [Open the CAIA companion for Honduras](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/honduras/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Guatemala](../guatemala/README.md) · [Country directory](../README.md) · [Mexico](../mexico/README.md)
