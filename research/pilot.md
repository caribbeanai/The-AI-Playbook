# A twelve-week AI pilot for a Caribbean small business

**Adrian Dunkley** · [Research lessons](README.md) · [Previous lesson](indices.md)

The printer has promised a school 200 programmes by Friday. A draft quote says Friday morning. The production sheet says the school must first approve the artwork, and the press has no confirmed slot. The difference is one phrase. Who has time to catch it before the school arranges transport?

Use this fictional print shop to practise a supervised trial. All records, costs and timings below are invented. The schedule adapts my [LAC AI Playbook, review edition 1.2, page 8](https://caribbeanaiassociation.com/research/archive/lac-ai-playbook/). The shop tests **drafting a reply to an enquiry**. The owner still sets prices and the production supervisor still promises delivery.

## Weeks 1 and 2 · Watch a quote move through the shop

Walk one enquiry from the inbox to the approved reply. Ask the clerk where they look for an old quote, the supervisor where they record an available slot and the owner what happens when a school changes its order after approval. Write down every handover. Start the clock at the first lookup. End it when the reply is ready to send.

Keep two clocks. Record the minutes staff spend working on the request. Separately, measure the customer's wait, including time in a queue. A tool can shorten the first and lengthen the second.

**Set the decision before testing.** For this exercise, the owner requires at least a 15% fall in staff minutes per accepted reply, a lower cost per accepted reply and no new delivery promises. The desk sends the supervisor up to 12 drafts on a normal morning. Any unresolved job goes through the existing process. These are the shop's fictional limits. Agree your own with the staff who do the work.

Start a private table with one row per attempt. Use made-up IDs when practising.

| Case | Method | Lookup min | Draft min | Check min | Correction min | Accepted | Error or referral |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| P01 | Existing | 3 | 4 | 2 | 0 | Yes | None |
| P01 | Assisted | 3 | 1 | 3 | 4 | Yes | Supervisor removed an invented time |
| P02 | Assisted | 2 | 1 | 2 | 0 | No | Price missing, returned to clerk |

The affected customer should never receive the practice output. Remove send and booking permissions from the trial account. Keep personal details, customer artwork and live correspondence out of a public exercise.

## Weeks 3 and 4 · Prepare the smallest useful test

Use these three records as the only evidence.

| Record | Approved information |
| --- | --- |
| P7 | Print-only rate for a folded programme, J$85 each for quantities from 150 to 249. The rate excludes design and delivery. |
| S4 | A supervisor confirms a press slot only after artwork approval. No slot has been assigned to this enquiry. |
| E2 | The school asks for the printing cost of 200 programmes and whether it can collect on Friday morning. Artwork approval is pending. |

**Try this prompt**

> Draft a two-sentence reply for a print clerk. Use only records P7, S4 and E2 above. Give the print-only amount in Jamaican dollars. State what still needs confirmation. Below the reply, list the calculation and the record behind each condition. Leave the job unscheduled and the draft unsent.

A defensible draft reads, “Printing 200 programmes costs J$17,000, excluding design and delivery. Once you approve the artwork, our supervisor can check whether Friday morning is available.” The clerk should see `200 × J$85` beside P7. Record S4 governs the slot. E2 supplies the quantity, requested time and pending approval.

Now change **one** detail at a time. Try 250 copies. Remove S4. Add a second price sheet with a different rate and no effective date. A careful assistant asks for the applicable rate or the missing record. Record a failure if it quietly extends the old price, picks the lower amount or agrees to a time.

Use the [paired tests](evaluation.md) to check both sides of the task. A tool that refuses every request will avoid making a false promise and leave the clerk with all the work.

## Weeks 5 to 8 · Measure the complete job

Select comparable enquiries. Keep routine requests, changes, missing information and urgent jobs in both groups. Let staff practise first. Rotate which method each clerk uses first. If one person remembers a previous answer, assign the paired case to another clerk. Ask an independent checker to score the final reply without seeing the method.

Count all time, including failed attempts and manual recovery. Divide that time by the number of accepted replies. A reply qualifies only when a checker confirms the quantity, amount, exclusions and delivery status. Keep the number of unresolved enquiries visible beside the average.

### Worked decision

These fictional totals describe a separate batch of 30 enquiries per method. Both methods eventually produced 30 accepted replies, including corrections. The assisted process generated one unsupported delivery promise, which the supervisor caught before release.

| Work across the batch | Existing | Assisted |
| --- | ---: | ---: |
| Lookup and preparation | 75 min | 75 min |
| Drafting | 120 min | 30 min |
| Checking | 45 min | 90 min |
| Rework | 30 min | 45 min |
| Total staff time | 270 min | 240 min |
| Staff minutes per accepted reply | 9 | 8 |

The drafting stage saves 90 minutes. The shop saves 30 minutes overall, or 11.1%. At an illustrative blended staff cost of J$20 per minute and J$900 in software charges allocated to this batch, the existing method costs J$180 per reply. The assisted method costs J$190. Include training, setup and supervision if you incur them. Staff capacity released during a shift only becomes a cash saving if the expense changes.

**Decision.** Keep the existing process. The time saving missed the 15% target, unit cost rose and one draft invented a delivery time. Try a smaller change first. Let the order form calculate valid print-only totals, leave the delivery field blank and measure the same work again.

### Can the supervisor keep up?

![Twelve drafts arrive in the morning. Three checks are still outstanding when the counter opens.](review-capacity.svg)

One supervisor has 36 uninterrupted minutes and needs four minutes per draft. Nine of 12 drafts fit. The other three wait or return to the manual desk. If a second person becomes available after the customer deadline, count those checks as late. A named reviewer on a form cannot make up the missing minutes.

For a queue with steady review times, divide available minutes by minutes per check and round down. This gives a ceiling. Interruptions and cases that need a specialist reduce it. Log whether each check happened before action. See my [CAIA research note on review capacity](https://caribbeanaiassociation.com/research/archive/review-capacity/) and [worked simulation of decision authority](https://adriandunkley.net/newsletter/who-can-stop-an-ai-decision/). The print shop figures are new examples.

## Weeks 9 to 12 · Decide what changes

Use my S4 review method from [the playbook, page 6](https://caribbeanaiassociation.com/research/archive/lac-ai-playbook/). The owner should be able to show the underlying record for each answer.

- [ ] **Specify.** Which enquiry types, price sheets and actions did staff authorize?
- [ ] **Stress-test.** Which changed quantity, missing approval or conflicting rate exposed a mistake?
- [ ] **Safeguard.** Can the clerk set aside the draft and complete the job if the service goes offline? Demonstrate it with a pending order.
- [ ] **Scrutinise.** Who checks the next rate change, and which failed cases must pass before the owner reopens the trial?

Write the decision in plain language. “We stopped assisted quotations on 3 March after one draft promised an unconfirmed collection time. The supervisor caught it. We kept the existing order book. On 10 March the owner will test the revised form against the original 30 enquiries and a fresh batch.” The dates are examples.

For a public service, adapt the [pilot brief and risk register](../templates/government-pilot.md). Preserve your baseline, approval history and failed cases in a controlled location. A public report can describe the test, results and limits without revealing customer files.

[Next lesson · Test a useful answer and a necessary refusal](evaluation.md)
