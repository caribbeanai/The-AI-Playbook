# Caribbean AI research you can test at work

**Adrian Dunkley** · [Return to the AI Playbook](../README.md)

A supervisor has 36 minutes to check 12 replies. A draft takes four minutes to verify. Three people will still be waiting when the counter opens. What should the team change before it accepts more work?

[Try the print shop exercise](pilot.md) with a colleague. One of you drafts the reply. The other has the price list and the authority to stop a false promise. Compare your decision with the worked example.

## Contents

| If you need to… | Start here | Leave with |
| --- | --- | --- |
| Explain a country score to a board | [1. Read the Caribbean AI indices](indices.md) | A dated estimate and a clear account of its limits |
| Check the arithmetic or change a scenario | [Notebook](index-lab.ipynb) · [CSV](caia-december-2026.csv) · [Python checks](verify_indices.py) | The 35 country and territory calculations, plus a local sensitivity test |
| Decide whether a small business should continue a trial | [2. Run a twelve-week comparison](pilot.md) | A cost per accepted reply, a staffing check and a decision record |
| Find out whether a public assistant can help without overstepping | [3. Test the service desk](evaluation.md) | Twelve fictional requests, an answer key and a review sheet |
| Teach a practical class | [4. Use the sector exercises](sector-labs.md) | Worked examples in education, agriculture, tourism and business services |

Read the worked examples without software. To reproduce the figures offline, download the repository and run `python research/verify_indices.py` with Python 3.9 or later. For interactive work, open the notebook in a Jupyter environment with a Python kernel. No model account, API key or paid service is required.

## Sources and how to use them

The [Caribbean AI Association](https://caribbeanaiassociation.com/) (CAIA) publishes research, teaching material and consultation proposals. Keep those categories separate in your own report.

| Source | What it supports | What still needs local evidence |
| --- | --- | --- |
| [Risk Index, December 2026](https://caribbeanaiassociation.com/ai-risk-index/map/) and [Opportunity Index technical note](https://caribbeanaiassociation.com/ai-opportunity-index/methodology/) | Score construction, input dates and economic scenarios | Product performance, adoption and actual costs at your organisation |
| [Caribbean AI Framework](https://caribbeanaiassociation.com/caribbean-ai-framework/) and [companion papers](https://github.com/adriandunkley/Caribbean-AI-Association/tree/main/countries) | Proposed projects and questions for local discussion | Adoption by any authority, results and local approval |
| [LAC AI Playbook](https://caribbeanaiassociation.com/research/archive/lac-ai-playbook/) and [human review note](https://caribbeanaiassociation.com/research/archive/review-capacity/) | A trial design and a way to estimate how many checks fit in a shift | Arrival patterns, qualified staffing and checks completed on time |
| [LAC Eval](https://caribbeanaiassociation.com/research/archive/lac-eval/) and [Caribbean AI Alignment](https://github.com/adriandunkley/Caribbean-AI-Framework) | Practice cases and a structured review of local suitability | Test cases that the supplier has never seen, reviewed in the languages people use |
| [Education evidence paper](https://caribbeanaiassociation.com/research/archive/education-evidence/) and [AI for Caribbeans](https://github.com/caribbeanai/AI-for-Caribbeans) | Questions for a school trial, teaching prompts and synthetic datasets | Unaided performance and teacher workload in the classroom |
| [Agent collaboration working paper](https://caribbeanaiassociation.com/research/archive/agent-collaboration-economy/) and [Jamaica jobs study](https://caribbeanaiassociation.com/research/archive/jamaica-jobs-export-demand/) | Simulations of cost, coordination, employment and demand | Verified work, rework, staffing changes and who benefits |

The [CSV](caia-december-2026.csv) joins the December 2026 [risk release](https://caribbeanaiassociation.com/ai-risk-index/map/scores.json) and [economic inputs and results](https://caribbeanaiassociation.com/ai-opportunity-index/methodology/) by CAIA code. It retains the economic source links and standardizes place names to the [framework register](https://github.com/adriandunkley/Caribbean-AI-Association/blob/main/data/jurisdictions.csv). Later editions may revise values. Keep the date with the extract and save any later edition separately.

## Credit and disclosure

Adrian Dunkley wrote these lessons and compiled the teaching extract. The AI Framework Committee of the Caribbean AI Association issued the consultation papers. I chaired that committee and led the writing. I also led the original risk index research. [CAIA credits Maestro AI Labs and the Association](https://caribbeanaiassociation.com/ai-risk-index/map/) for the index and engineering. Maestro AI Labs provides commercial AI services. I founded StarApple AI and the Caribbean AI Association.

When you reuse a worked example, keep the author, edition, source and any changes together. Credit the original providers for data and studies. A result reproduced from these files checks the arithmetic. It does not independently validate the underlying assumptions.
