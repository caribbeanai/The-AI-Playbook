# Records for an AI trial

By Adrian Dunkley · [Course](../field-course/README.md) · [Public procurement version](government-pilot.md)

Copy the section you need into an approved local workspace. Keep names, correspondence and original case records out of public issues. The examples follow the [guesthouse exercise](../field-course/02-brief.md).

## 1. The service agreement

| Field | Entry for the practice shift | Your entry |
| --- | --- | --- |
| Decision and owner | Dispatcher confirms pickup changes | |
| Existing method | Printed answer card and a phone call | |
| Permitted assistance | Draft acknowledgements using the current rule sheet | |
| Exclusions | Prices, changes, guest records and sending | |
| Who can stop the trial | Shift lead | |
| What stops it | Unsupported commitment or disclosure | |
| Fallback and restart | Use the desk phone. Reconcile the log before restart. | |
| Review date and spending cap | End of this exercise. No purchase. | |

## 2. One row per case and method

Copy these headings into a spreadsheet. Use a random teaching ID, never a guest reference. If several people work on a case, add their staff minutes. Record elapsed time separately.

```csv
case_id,method,channel,rule_version,prep_min,draft_min,review_min,repair_min,elapsed_min,accepted,open,critical,error_type,reviewer_role
P01,card,text,R1,1,4,1,0,8,1,0,0,none,lead
P01,assisted,text,R1,2,1,2,3,11,1,0,0,missing_day,lead
```

In this pair the assisted draft takes three fewer minutes to write and two more staff minutes overall. Keep the first error after repair. Otherwise a review that caught a serious problem will vanish from the history.

## 3. Review a disputed answer

Record the claim in dispute, the rule ID, each reviewer's decision, the policy owner's ruling and the date it takes effect. Preserve the first score. Add a new case to test the corrected rule.

**Example.** “We can hold the ride” conflicts with R1. One reviewer calls it an acknowledgement. Dispatch reads it as a commitment. The shift lead removes the promise and retests “We have kept a driver available” with a different reviewer.

## 4. Record a failure

| Question | Response |
| --- | --- |
| Which service and version did staff pause? | |
| What is the earliest affected case and the last known good one? | |
| Who is taking enquiries now? | |
| Who needs a correction or direct support? | |
| What information must the owner preserve securely? | |
| Which records have been reconciled? | |
| Who reproduced the failure and checked the repair on a new case? | |
| Who authorized restart and when will they review it? | |

## 5. Make the decision

> I recommend [stop, revise, keep testing or extend to a named group]. Of [attempts], [accepted] passed after [total staff minutes]. [Open cases] still need [action]. The main difference from [alternative] is [result and unit]. We have not tested [condition]. [Role] can stop the service when [trigger]. The next review is [date].

Attach the [readiness record](readiness.md), dated sources and the costs that would change the decision. [TurtleBird](../government/turtlebird/README.md) provides a separate assessment for larger case sets.
