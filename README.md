<p align="center"><img src="assets/caribbean-ai-playbook-cover.png" alt="Caribbean AI Playbook by Adrian Dunkley, illustrated hawksbill sea turtle book cover" width="310" /></p>

# Caribbean AI Playbook for business and government

By [Adrian Dunkley](https://adriandunkley.net/)

[Find your country or territory](countries/README.md) · [Choose your occupation](countries/by-task.md) · [Run a twelve-week pilot](field-course/README.md) · [Open the CAIA research](research/README.md) · [All books](https://github.com/adriandunkley/AI-Textbooks)

A ferry is late. Your guest wants to know whether a driver will wait. An AI assistant can draft the reply in seconds. Who can promise the ride? [Try the first exercise](field-course/02-brief.md) with a colleague and a printed policy.

## Table of contents

| Section | Start with a decision |
| --- | --- |
| [1. Countries and territories](countries/README.md) | Choose a local case from 35 Caribbean jurisdictions and nine mainland comparisons. [Browse the illustrated editions](countries/covers.md). |
| [2. The twelve-week course](field-course/README.md) | Decide whether a guesthouse should pay for AI drafting. Compare preparation, checks and callbacks with a printed answer card. |
| [3. Sector workshops](field-course/07-workshops.md) | Reconcile a produce order, translate a school notice or check a dispatch register. |
| [4. CAIA research and data](research/README.md) | Reproduce the December 2026 indices, inspect missing inputs and calculate a change in assumptions. |
| [5. Government services](government/README.md) | Select one of [39 proposals](government/use-cases.md) and assign an owner. [Structured catalogue](government/use-cases.json). |
| [6. TurtleBird](government/turtlebird/README.md) | Test the evidence for release and rehearse a pause. |
| [7. Documents to copy](templates/pilot-records.md) | [Prompt cards](field-course/prompts.md) · [20 checks](templates/readiness.md) · [Procurement and pilot template](templates/government-pilot.md) |
| [8. Evidence and methods](field-course/08-evidence.md) | Separate a published result from an estimate, a proposal or an invented example. |
| [9. Teaching and maintenance](MAINTAINING.md) | Check a lesson with a reader, cite a revision and test links. |

### Start with a local question

[Will a spelling change hold up a Jamaican grant?](countries/jamaica/README.md) · [Has water demand risen in Barbados?](countries/barbados/README.md) · [Which guides did a tourism assistant leave out in Mexico?](countries/mexico/README.md)

### Work offline

Download the repository using **Code → Download ZIP** and extract it. Read the Markdown files in a text editor. For a calculation, run these commands from the extracted folder using Python 3.10 or later. The exercises use the standard library and need no API key. Open the [cost notebook](field-course/practice.ipynb) or [index notebook](research/index-lab.ipynb) in a Jupyter environment if you want to change the examples.

```bash
python3 field-course/practice.py
python3 research/verify_indices.py
python3 scripts/validate_content.py
```

I founded StarApple AI and have worked with the Caribbean AI Association on the research used here. See the [credits and interests](research/README.md#credit-and-disclosure). The [regional Playbook website](https://aiplaybooklac.com/) also covers professions and industries across Latin America and the Caribbean. The [earlier website address](https://aiplaybooklac.netlify.app/) is retained for readers of previous editions.

## Choose a path

| Your role | Start here | Useful outcome |
| --- | --- | --- |
| A minister, permanent secretary or agency leader | [Government overview and 90-day approach](government/README.md) | Choose a bounded service problem and accountable owner |
| A frontline public-service officer | [Assistive use cases in your functional area](government/use-cases.md) | Draft, summarise or find approved information with review |
| A digital, data or technology team | [Caribbean readiness and safeguards](government/caribbean-readiness.md) | Plan data, integration, evaluation and continuity controls |
| A procurement, legal, security or audit officer | [Pilot and procurement templates](templates/government-pilot.md) | Ask concrete questions and define acceptance/exit gates |
| A business, educator or regional practitioner | [Repository use guide](docs/using-this-repository.md) and [Playbook website](https://aiplaybooklac.com/) | Adapt the material to your context without treating it as a deployed product |

## Government coverage

The catalogue proposes 39 uses across 13 public functions. Each function includes assistance with a task, a wider workflow and an advanced option with additional oversight.

1. Finance, revenue and customs
2. Agriculture and food security
3. Climate and disaster management
4. Health and public health
5. Education and training
6. Labour and social protection
7. Tourism, culture and creative industries
8. Transport and public infrastructure
9. Energy, water and utilities
10. Environment, oceans and fisheries
11. Justice and public safety administration
12. Foreign affairs, citizen services and local government
13. Internal HR, procurement and audit

Every card includes value, data, process, tools, a fictional sample output, risks, controls, metrics, dependencies and complexity. These are proposed implementation patterns, **not claims of deployed government systems**. They do not authorise automated benefit denial, clinical decisions, policing profiles, immigration decisions or other consequential decisions about people.

## Caribbean-first implementation

Local languages and dialects, small populations, uneven data, hurricane resilience, low bandwidth, accessibility, public accountability and cross-border data handling are design requirements. Use the [readiness guide](government/caribbean-readiness.md) before choosing a tool. Jurisdictions have different laws and mandates; verify applicable requirements locally.

## Evidence, contributions and reuse

- [Official references and evidence boundaries](government/sources.md)
- [Contribution guide](CONTRIBUTING.md)
- [Discoverability and publishing notes](docs/discoverability.md)
- [MIT licence](LICENSE), preserved from the original repository

These lessons are for education. Obtain relevant local professional advice before making legal, medical or engineering decisions. Source documents retain their own rights. Never upload private client, citizen, child, patient, employee, taxpayer, security or confidential government data here.

## Citation and editions

[Cite this book](CITATION.cff) · [Attribution and integrity checks](ATTRIBUTION.md) · [DUNKLEY book directory](https://github.com/caribbeanai/The-AI-Playbook/blob/main/BOOKS.md)
