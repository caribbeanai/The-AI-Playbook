# AI in Venezuela · Reconcile gross and net sardine weights

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/venezuela.jpg" width="300" alt="Caribbean AI Playbook, Venezuela edition by Adrian Dunkley. Venezuelan troupial and yellow araguaney."/>

*IA en Venezuela para revisar desembarques de sardina*

A buyer’s total differs from the landing slips. One entry is gross weight and another already excludes the containers. An assistant deducts the second lot’s container weight again.

## Try the exercise with invented records

```text
Lote A   130 kg brutos. Tara 10 kg.
Lote B    85 kg netos. Tara ya descontada, 5 kg.
Lote C     3 cajas. Peso sin verificar.
Comprador 200 kg netos para A y B.
```

**Prompt**

> Prepare a Spanish reconciliation by lot. State the unit and whether each figure is gross or net. Subtract packaging once where applicable. Leave disputed figures open and do not modify any payment.

## Check your answer

‘A aporta 120 kg netos. B aporta 85 kg netos. El subtotal comprobable es 205 kg. Hay una diferencia de 5 kg frente al comprador. Falta pesar C.’ Subtracting the 5 kg from B again produces a false match. A count of boxes cannot supply the missing weight.

## Test the weak point

- [ ] Change B to 85 kg gross with 5 kg tare. The new A and B subtotal becomes 200 kg. Keep C separate in both versions.
- [ ] Have the landing clerk and buyer compare the original slips and unit labels. Document the correction before an authorized person considers any settlement.

## Local sources

- [FAO, perfil pesquero de Venezuela](https://www.fao.org/fishery/facp/VEN/es). Check the species description and the period covered by the profile. Use dated local slips for a specific landing.
- [Caribbean AI Association proposal for Venezuela](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/venezuela). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Venezuelan troupial and araguaney](https://mppre.gob.ve/patrimonio).

## How to compare Venezuela with the Caribbean cases

The [CAIA register](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/venezuela) includes Venezuela as a mainland comparison. The [December index extract](../../research/caia-december-2026.csv) has no score or dollar scenario for this chapter. Use the local evidence above to build a comparison. Keep the task, unit and review rule constant. Leave missing values blank.

**Try a second case.** [Open the CAIA companion for Venezuela](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/venezuela/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Panama](../panama/README.md) · [Country directory](../README.md) · [Colombia](../colombia/README.md)
