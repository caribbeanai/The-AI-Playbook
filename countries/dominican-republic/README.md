# AI in the Dominican Republic · Check what the hotel forecast counts

By Adrian Dunkley · [All editions](../README.md) · [Caribbean AI Playbook](../../README.md)

<img src="../../assets/editions/dominican-republic.jpg" width="300" alt="Caribbean AI Playbook, Dominican Republic edition by Adrian Dunkley. Palmchat (cigua palmera) on palm."/>

*IA en República Dominicana para revisar la ocupación hotelera*

An operator in Puerto Plata sees a national passenger forecast and a room-night forecast for one property. Which one can help the housekeeping supervisor plan the week?

## Try the exercise with invented records

```text
Country   12,000 projected air passenger arrivals this week
Hotel     40 rooms available on each of 7 nights
Hotel     196 room-nights booked this week
Draft     196 guests will arrive on Monday
```

**Prompt**

> Label the geography, time period and unit of each row. Calculate occupancy for the hotel if possible. Explain what is missing for a daily staffing decision.

## Check your answer

The hotel has 280 available room-nights. Booked occupancy is 196 ÷ 280 = 70%. Neither the number of distinct guests nor Monday’s arrivals follows from that ratio. Ask for a daily list of room departures, stays and arrivals before assigning shifts.

## Test the weak point

- [ ] Close four rooms for the full week, keeping bookings constant. Capacity becomes 252 room-nights and booked occupancy rises to about 77.8%.
- [ ] Ask the supervisor to label every export with its region and unit. Reject any table that divides national passenger counts by the hotel’s capacity.

## Local sources

- [SITUR, Dominican Republic Ministry of Tourism](https://situr.mitur.gob.do/estadisticas). Compare the series for arrivals and regional hotel occupancy. Record the time unit beside each number.
- [Caribbean AI Association proposal for Dominican Republic](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries/dominican-republic). The case draws on this proposal. The records here are invented.
- **Illustration references** · [Palmchat or cigua palmera](https://fondomarena.gob.do/index.php/noticias/item/481-la-cigua-palmera-dulus-dominicus-pertenece-a-una-familia-monoespecifica-dulidae).

## What the December 2026 indices say about Dominican Republic

| CAIA measure | Reading | How to interpret it |
| --- | --- | --- |
| [AI risk score](https://caribbeanaiassociation.com/ai-risk-index) | 47 on 2026-12-07 | Current. December coverage was 9 of 9 inputs. |
| [Annual gross opportunity in services](https://caribbeanaiassociation.com/ai-opportunity-index) | US$576,011,518 | Base scenario before implementation and oversight costs. |
| Alternative scenarios | Low US$107,363,211 · High US$1,556,934,961 | Two sets of assumptions about the same year. |

These figures cannot predict how well the exercise above will work. The risk score measures pressure under a model. It cannot give you the probability of a specific failure. The dollar figures combine modelled revenue increases and operating savings. Look up **DOM** in the [source extract](../../research/caia-december-2026.csv) and check the [methods](../../research/indices.md) before quoting them.

**Try a second case.** [Open the CAIA companion for Dominican Republic](https://caribbeanaiassociation.com/caribbean-ai-framework/countries/dominican-republic/) and compare its proposal with your answer. Use the [decision record](../../templates/pilot-records.md) to document the evidence and who can stop the trial.

[Dominica](../dominica/README.md) · [Country directory](../README.md) · [French Guiana](../french-guiana/README.md)
