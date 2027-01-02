# AI in Martinique · Compare the delivered cost of a school order

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/martinique.jpg" width="300" alt="Caribbean AI Playbook, Martinique edition by Adrian Dunkley. Hummingbird and heliconia."/>

*IA en Martinique pour comparer les prix à la cantine*

A school kitchen needs 24 kg of vegetables. An assistant picks the supplier with the cheaper bag. The two bags hold different weights, and one supplier charges for delivery.

## Try the exercise with invented records

```text
Supplier A   4 kg bag, €8.40. Delivery €6 per order.
Supplier B   6 kg bag, €13.50. Delivery included.
Both can supply 24 kg. All prices use the same tax basis.
```

**Prompt**

> Calculate the number of whole bags, product cost, delivery and delivered cost per usable kilogram. Assume no waste. State which price change would reverse the ranking. Keep the purchase in draft.

## Check your answer

A costs 6 × €8.40 + €6 = €56.40, or €2.35/kg. B costs 4 × €13.50 = €54, or €2.25/kg. B is cheaper by €2.40. If A’s delivery falls below €3.60, A wins. Exactly €3.60 produces a tie.

## Test the weak point

- [ ] Change demand to 25 kg. A now requires seven bags for €64.80, B five bags for €67.50. Ask the cook what happens to the surplus.
- [ ] Have the buyer check bag weights, delivery terms and dates against the quotes. Check that the comparison still covers the full order.

## Local sources

- [DAAF Martinique, mercuriales](https://daaf.martinique.agriculture.gouv.fr/les-mercuriales-r320.html). Compare a dated market observation with an actual delivered quote. Record the sales location and the unit of sale.
- [Caribbean AI Association proposal for Martinique](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/martinique). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Martinique hummingbirds](https://www.martinique.org/fr/tout-savoir/biodiversite).

## What the December 2026 indices say about Martinique

| CAIA measure | Reading | How to interpret it |
| --- | --- | --- |
| [AI risk score](https://caribbeanaiassociation.com/ai-risk-index) | 5 on 2026-10-06 | Carried forward from October, provisional. December coverage was 2 of 9 inputs. |
| [Annual gross opportunity in services](https://caribbeanaiassociation.com/ai-opportunity-index) | US$50,888,229 | Base scenario before implementation and oversight costs. |
| Alternative scenarios | Low US$9,552,552 · High US$137,368,863 | Two sets of assumptions about the same year. |

These figures cannot predict how well the exercise above will work. The risk score measures pressure under a model. It cannot give you the probability of a specific failure. The dollar figures combine modelled revenue increases and operating savings. Look up **MTQ** in the [source extract](../../research/caia-december-2026.csv) and check the [methods](../../research/indices.md) before quoting them.

**Try a second case.** [Open the CAIA companion for Martinique](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/martinique/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Jamaica](../jamaica/README.md) · [Country directory](../README.md) · [Montserrat](../montserrat/README.md)
