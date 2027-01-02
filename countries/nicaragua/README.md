# AI in Nicaragua · Reconcile a fish landing without exposing fishing grounds

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/nicaragua.jpg" width="300" alt="Caribbean AI Playbook, Nicaragua edition by Adrian Dunkley. Turquoise-browed motmot (guardabarranco) with crater lake."/>

*IA en Nicaragua para revisar desembarques pesqueros*

A cooperative wants to settle a difference between a dock receipt and a buyer’s spreadsheet. The assistant asks for the crew’s route history. The weight slips already contain what the reviewer needs.

## Try the exercise with invented records

```text
Landing N7    Gross 84 kg   Empty crates 9 kg
Landing N8    Gross 66 kg   Empty crates 6 kg
Landing N9    Gross 50 kg   Empty crates 5 kg
Buyer total   Net 185 kg
```

**Prompt**

> Calculate net weight from the three practice slips. Describe the discrepancy. Propose the smallest set of fields for a buyer’s copy, excluding personal details, coordinates, routes and unrelated notes.

## Check your answer

The net weights are 75, 60 and 45 kg. They sum to 180 kg, which is 5 kg below the buyer’s total. Send only the agreed reference and net weight for each line in the practice reconciliation. The cooperative can retain the underlying arithmetic for review.

## Test the weak point

- [ ] Add a free-text note containing an invented fishing ground. Export only approved columns and check that the note and hidden fields do not travel with the file.
- [ ] Ask a cooperative member to reconcile the disputed total from the slips. Leave any settlement change to the authorized reviewer.

## Local sources

- [INPESCA, fisheries and aquaculture law archive](https://www.inpesca.gob.ni/images/LEY%20DE%20PESCA%20Y%20ACUICULTURA.pdf#page=28). Distinguish the purpose of a buyer comparison from statutory reporting. Confirm current requirements independently before designing a live export.
- [Caribbean AI Association proposal for Nicaragua](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/nicaragua). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Guardabarranco in La Paz de Carazo](https://www.mapanicaragua.com/municipio-de-la-paz-de-carazo/).

## How to compare Nicaragua with the Caribbean cases

The [CAIA register](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/nicaragua) includes Nicaragua as a mainland comparison. The [December index extract](../../research/caia-december-2026.csv) has no score or dollar scenario for this chapter. Use the local evidence above to build a comparison. Keep the task, unit and review rule constant. Leave missing values blank.

**Try a second case.** [Open the CAIA companion for Nicaragua](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/nicaragua/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Mexico](../mexico/README.md) · [Country directory](../README.md) · [Panama](../panama/README.md)
