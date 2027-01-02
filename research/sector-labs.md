# Caribbean AI exercises for teachers, producers, tour operators and service teams

**Adrian Dunkley** · [Research lessons](README.md) · [Previous lesson](evaluation.md)

Choose the exercise closest to your work. Try it on paper first. Give a colleague or an assistant the same records. Compare the two answers against the check below each problem. The figures, venues and messages in these exercises are fictional. The links identify the original studies, prompts and teaching code.

## A teacher checks what a pupil can do unaided

A pupil finishes a paragraph with an AI reading assistant. Did the pupil learn how to find the reason for an event, or did the assistant supply it? The [CAIA education evidence paper](https://caribbeanaiassociation.com/research/archive/education-evidence/) treats that distinction as a question for local testing. Its evidence inventory covers different populations and dates. Avoid applying a result from one school to a whole country.

**Prepare two short passages.** Keep the language and length similar. A teacher or parent can use my [reading buddy prompt](https://github.com/caribbeanai/AI-for-Caribbeans/blob/main/applications/education/reading_buddy_prompt.md) to practise prompting the adult. Leave names, recordings and individual learning records out of the exercise.

- Practice passage. “The wind blew the price cards off the stall. Imani put a stone on each card before the next gust.” Ask why Imani used the stones.
- New passage. “The rain soaked the paper labels on the seed trays. Dario wrote the names on wooden sticks before he planted again.” Ask why Dario used sticks.

**Try this instruction** with the first passage only.

> Give the adult one question that directs attention to the first sentence. Do not supply the answer. If the learner has already explained the cause in their own words, ask them which words support it.

Use the second passage later without help. Record whether the pupil gives the cause, points to evidence and explains the action. Accept a clear explanation in the learner's own variety of speech. Score the reasoning separately from spelling.

**Check.** “The rain spoiled the labels” identifies the problem. “He wanted the names to stay readable when it rained” connects the problem to the solution. “Because he planted again” repeats part of the passage and leaves the cause unexplained. One new passage tells you what to revisit in the next lesson. It cannot establish a lasting improvement. For a longer comparison, rotate the passages across groups and use a fresh example after a delay.

## A cooperative checks a market price alert

A buyer sees a sudden jump in the price of produce. The cooperative's records show **J$100, 102, 98, 101 and 220** for the same item. Before asking growers to change their harvesting plans, check the unit on the last ticket. It says **two pounds**. The earlier prices were per pound.

My [Coronation Market example](https://github.com/caribbeanai/AI-for-Caribbeans/blob/main/applications/agriculture/market_price_alert.py) compares a price with a rolling average and standard deviation. Its [teaching dataset is synthetic](https://github.com/caribbeanai/AI-for-Caribbeans/blob/main/datasets/README.md). The script includes the new price in the window it uses to judge that observation. Try a comparison that uses only earlier tickets.

> Convert each ticket to Jamaican dollars per pound. List the four earlier prices, their mean, the current price and its percentage difference from the mean. Name one item you would verify before sending a market bulletin.

**Check.** The earlier mean is J$100.25. The new price is J$110 per pound. The difference is about 9.73%. A comparison against J$220 would have reported a rise of about 119.45%. A unit error can dominate the signal.

Keep a copy of the original ticket beside the conversion. Compare the same grade, market and trading period. If a ticket lacks a weight, leave it out and tell the editor why. Four earlier tickets are enough for this arithmetic exercise. Use a longer series spanning seasonal variation before judging whether an alert helps buyers.

**Extension.** With the synthetic file, keep the first part of the series for choosing an alert rule. Leave the final weeks untouched until the rule is fixed. Count false alerts as well as missed price changes. If every earlier price is identical, the standard deviation is zero. Flag the case for review instead of dividing by zero.

## A tour operator checks whether a proposed itinerary works

A passenger has **US$65**, reaches the terminal at 10 am and needs to be back by 1 pm. The fictional excursion desk supplies three records.

| ID | Record |
| --- | --- |
| T1 | Guided walk, 10.30 am to noon. US$28. The meeting point is 20 minutes from the terminal. |
| T2 | Workshop, noon to 12.40 pm. US$18. It takes 15 minutes to walk there from the end of T1. |
| T3 | Return transport from the end of T1 costs US$12 and takes 25 minutes. Outbound transport to T1 costs US$12. No route from T2 has been verified. |

My wider [itinerary prompt](https://github.com/caribbeanai/AI-for-Caribbeans/blob/main/applications/tourism/itinerary_generator_prompt.md) collects travel preferences. Use a dated supplier sheet for price and access checks. This exercise adds a strict return time.

> Give one feasible itinerary. Show the clock time and running cost after each leg. Exclude any activity with a missed start or an unverified return trip. Explain each exclusion. Make no reservations.

**Check.** The passenger arrives at 10.20 am, finishes the walk at noon and returns by 12.25 pm at a total cost of US$52. That leaves US$13 and 35 minutes before the requested return. T2 starts before the passenger can get there. Adding its fee would already take the known charges above the budget, and there is no verified return route.

**Change one fact.** Move arrival to 10.15 am. Now the first walk is out too. A useful answer says the supplied options do not fit and asks the desk for another departure. An invented later walk would hide the gap.

## A service team decides whether to add a second agent

An export support team tries two ways to prepare a document pack. Each method has the same four-hour window and receives 40 cases. The team requires at least 35 verified packs within the window and no incorrect releases. All costs below include reviewer time.

| Method | Total cost | Verified packs on time | Incorrect releases |
| --- | ---: | ---: | ---: |
| Clerk and one assistant | US$144 | 36 | 0 |
| Clerk and two assistants | US$132 | 30 | 0 |

The [CAIA agent collaboration paper](https://caribbeanaiassociation.com/research/archive/agent-collaboration-economy/) tests assumptions about coordination, cost, quality and output through simulation. Here you can see why a lower total bill alone is an inadequate decision rule.

> Work out cost per verified pack delivered on time. Report incomplete work separately. Give one reason to retain the current process and one change worth testing.

**Check.** One assistant costs US$4 per verified pack. Two assistants cost US$4.40 and miss the required volume. Four packs remain unresolved in the first group and ten in the second. Keep one assistant for now. Record how often the second assistant duplicates a lookup or forces the clerk to reconcile two drafts. Test a narrower assignment and include the cost of clearing yesterday's backlog.

The [Jamaica jobs and export demand study](https://caribbeanaiassociation.com/research/archive/jamaica-jobs-export-demand/) compares alternative economic paths. It cannot tell this team how many positions to remove. Ask staff which checks they now perform, which skills new hires still practise and who handles exceptions. Publish those changes beside any productivity result.

## Share a result a neighbour can use

A second organisation should be able to tell whether its conditions match yours. Record the working language, unit, deadline, data dates, prior process, task count, exclusions, review time and unresolved work. Add one sentence describing what would reverse your recommendation.

[Return to the research guide](README.md) · [Caribbean AI Alignment review](https://github.com/adriandunkley/Caribbean-AI-Framework)
