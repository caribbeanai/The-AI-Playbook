# AI in Panama · Separate a forecast from a confirmed slot

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/panama.jpg" width="300" alt="Caribbean AI Playbook, Panama edition by Adrian Dunkley. Harpy eagle with raised crest."/>

*IA en Panamá para revisar reservas de tránsito*

A customer sees ‘likely Tuesday’ in a planning file. The draft message says ‘confirmed Tuesday’. A shipping clerk wants a rule that catches the change before a customer makes arrangements.

## Try the exercise with invented records

```text
Planning file   P1 Tuesday 90% likelihood. P2 Wednesday 55%.
Booking log     P1 request submitted. No confirmation.
Booking log     P2 Wednesday confirmed, reference R-7.
Later notice    No changes reported.
```

**Prompt**

> Construct a confirmation table from the invented planning and booking files. Name the record behind each status. Draft one internal note per vessel. Issue no sailing instruction.

## Check your answer

P1 is pending despite the higher forecast. P2 has a Wednesday confirmation tied to R-7. The planning percentage measures expectation in this example. It has no power to create or cancel a booking.

## Test the weak point

- [ ] Add a later cancellation for R-7. The log should show the earlier confirmation and the cancellation in order. Neither vessel now has a confirmed slot.
- [ ] Ask the booking clerk to verify the latest operator entry and applicable notice before any customer communication. Keep the planning file separate.

## Local sources

- [Panama Canal Authority, transit reservation system notice](https://pancanal.com/wp-content/uploads/2026/12/N07-2027-Booking-system-ENE2027_-1.pdf#page=4). Find the document’s effective period and distinguish a published booking procedure from confirmation for a specific vessel.
- [Caribbean AI Association proposal for Panama](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/panama). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Harpy eagle](https://miambiente.gob.pa/miambiente-fortalece-la-sensibilizacion-sobre-la-proteccion-del-aguila-harpia/).

## How to compare Panama with the Caribbean cases

The [CAIA register](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/panama) includes Panama as a mainland comparison. The [December index extract](../../research/caia-december-2026.csv) has no score or dollar scenario for this chapter. Use the local evidence above to build a comparison. Keep the task, unit and review rule constant. Leave missing values blank.

**Try a second case.** [Open the CAIA companion for Panama](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/panama/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Nicaragua](../nicaragua/README.md) · [Country directory](../README.md) · [Venezuela](../venezuela/README.md)
