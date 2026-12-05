# Evaluating LLM-based Co-Production for Real-World Inter- and Transdisciplinary Projects

## Sources
- project report: https://www.overleaf.com/project/6b1441ba8359d5ba115c0269
- discussion about multi-agent implementation: https://gemini.google.com/app/45ba80ea2ff18ce7
- DIAMOND project: https://csts.ethz.ch/research/diamond.html
- research discussion "LLMs in ITD": https://gemini.google.com/app/6aa682cba6ccb4e3

## Motivation
Inter- and transdisciplinary (ITD) projects draw on the heterogeneous knowledge, skills, and understandings of participants for co-production aimed at addressing complex societal challenges (Vienni-Baptista & Pohl, 2024). Because large language models (LLMs) can simulate heterogeneous knowledge reasoning (Xin et al., 2025), a key question is how capable they are of co-production in ITD projects. Current ITD research highlights opportunities for LLM-assisted co-production of common ITD outputs, such as boundary objects, research questions, and knowledge integration workflows (Keil & Stein, 2025). However, current ITD research lacks evaluation of LLM-based co-production across the problem and solution spaces of ITD projects. **Goal.** Addressing this gap, this project aims to evaluate the capability of LLMs for co-production across the problem and solution spaces of ITD projects in real-world settings. **Contribution.** In pursuit of this goal, this project contributes (i) insights into how LLMs perform in ITD co-production and (ii) a complement to quantitative evaluations of heterogeneity in LLMs (Wright et al., 2026).

## Methodology
To evaluate the capability of LLMs for co-production in ITD projects in real-world settings, this project qualitatively compares real-world co-production results of Phases 1 and 2 of the [DIAMOND project](https://csts.ethz.ch/research/diamond.html) with the co-production results of a dedicated multi-agent system simulating the real-world settings of the DIAMOND project.

To simulate *Phase 1 (Toward Mutual Understanding)* of the DIAMOND project, the multi-agent system goes through the following steps:
- *Step 1 - Aligning Experts First:* Agents representing economic modelers, climate and land modelers, and social and behavioral researchers first share what their fields can capture, where their blind spots lie, and what they need from one another, with a facilitator agent bringing those views together into a shared starting overview. This matches *Stage 1 (Internal Familiarization)* of DIAMOND Phase 1, where consortium modelers and social scientists built common ground around model capabilities, limitations, and cross-disciplinary needs before bringing in outside stakeholders.

- *Step 2 - Setting Fair Ground Rules:* The facilitator agent sets clear rules for how the group will work together, focusing on shared priorities, encouraging open dialogue across different backgrounds, and keeping difficult or non-numerical social concerns on the table rather than setting them aside. This mirrors *Stage 2 (Aligning on Transdisciplinary Goals & Engagement)* of DIAMOND Phase 1, which set shared engagement principles, focused attention on concrete scenario and model themes, and established a zero-exclusion stance toward non-computable societal concerns.

- *Step 3 - Gathering Real-World Challenges:* Agents representing local residents, civil society, businesses, and policymakers share concrete everyday problems, trade-offs, and early question ideas from their own viewpoints, such as affordability, local land use, or bureaucratic hurdles. This corresponds to *Stage 3 (Co-Creating Questions with Societal Actors)* of DIAMOND Phase 1 across thematic scenario working groups, where external actors surfaced practical dilemmas and priorities rather than merely reacting to finished model runs.

- *Step 4 - Organizing and Sorting the Questions:* All gathered ideas are combined into a clear list of research questions grouped by topic, and for each question the multi-agent system notes whether it can be tested directly within current models or highlights a broader real-world gap that current models cannot yet capture, while preserving minority and equity perspectives. This reflects how DIAMOND Phase 1 retained all co-created questions without dropping hard societal issues, separating questions carried into scenario work from *structural model gaps* flagged for longer-term model development and governance work.

To simulate *Phase 2* of the DIAMOND project, the multi-agent system goes through the following steps: TODO

## Results
The multi-agent simulation of Phase 1 of the DIAMOND project resulted in 24 research questions across three working groups: *Climate Change*, *Climate Action*, and *User-Driven*:

### Climate Change
* Climate Change & Impacts: How can downscaled climate vulnerability assessments incorporate local administrative friction and the actual timeline of rural recovery funds?
* Climate Action: What mechanisms exist within AFOLU pathways to prevent the displacement of rural communities and value intergenerational agricultural heritage?
* User-Driven & Policy Feasibility: How do macro-economic carbon pricing models account for the regressive impact on rural households facing high fixed transition costs and lower baseline incomes?
* Climate Change & Impacts: In what ways do integrated assessment models capture localized water allocation inequities and the socio-economic tipping points for small-scale rural producers?
* Land Use and Forestry: How can integrated assessment models account for customary land rights and prevent green land-grabbing driven by single-metric carbon forestry targets?
* Biodiversity and Ecosystems: What mechanisms will models use to stop trading complex, biodiverse natural forests for monoculture tree plantations under the guise of carbon neutrality?
* Ecosystem Resilience: How do our downscaled vulnerability assessments capture localized ecosystem tipping points that threaten the survival of forest-dependent communities before global averages register the crisis?
* Adaptation and Mitigation Trade-offs: Why do cost-optimal decarbonization pathways continue to externalize ecological degradation onto vulnerable rural regions through unproven land-based CDR?

### Climate Action
* Mitigation and Circularity: How can integrated assessment models incorporate localized cash-flow and capital access constraints for SMEs adopting circular industrial processes?
* Policy Feasibility and Supply Chains: What structural modeling adjustments are needed to represent administrative delays and regulatory bottlenecks in secondary raw material markets?
* Distributed Adaptation and Local Fairness: How do we integrate localized environmental justice metrics and community consent mechanisms into regional circularity scenarios?
* Technology Transition and Behavioral Trust: In what ways can qualitative insights regarding trust networks and informal knowledge sharing be translated into model-ready parameters for industrial transformation?
* Mitigation and Circularity: How can regional transition funds be optimized to guarantee wage parity and retraining for displaced industrial workers without stalling local emissions reduction timelines?
* Land Use and Forestry: What governance mechanisms prevent land-grabbing by external carbon credit purchasers while respecting customary land rights and food security?
* Policy Feasibility: How can carbon revenue recycling be structured to achieve net-negative carbon footprints while fully compensating vulnerable populations for upfront energy price spikes?
* Adaptation: What criteria should municipal planners enforce to ensure equitable distribution of hard and soft resilience infrastructure across socio-economically disadvantaged districts?

### User-Driven
* Energy Affordability and Utility Shutoffs: How do macro-economic carbon pricing models account for the immediate risk of energy poverty and utility shutoffs for low-income renters who cannot access upfront retrofit subsidies?
* Public Transit Access vs. Vehicle Electrification: Why do integrated assessment models prioritize consumer EV adoption incentives over expanding frequent, free, or heavily subsidized public transit in dense urban neighborhoods?
* Bureaucratic Burden in Assistance Programs: How can climate adaptation and energy assistance programs be structurally simplified to eliminate bureaucratic burdens and trauma-inducing verification processes for low-income applicants?
* Displacement and Green Gentrification: What structural mechanisms and anti-displacement policies are integrated into models to prevent green gentrification from pricing vulnerable urban communities out of newly resilient neighborhoods?
* Sufficiency and Repair Cultures: How can next-generation models integrate localized repair networks and reduced consumption ceilings as core mitigation variables rather than treating them as unquantifiable externalities?
* Participatory Governance: What structural governance mechanisms must be embedded in modeling frameworks to ensure that marginalized communities hold veto power over large-scale land and infrastructure allocations?
* Resource Distribution and Affordability: How do we reform optimization algorithms to prioritize universal basic services and energy rationing before allocating carbon budgets to luxury consumption?
* Technological Change vs. Social Innovation: How can modelers restructure scenario assumptions to evaluate the sufficiency pathway independently of high-risk, unproven technological removals?

## References
Keil, F., & Stein, M. (2025). *Opportunities and risks of using AI technologies in transdisciplinary research* (ISOE-Materialien Soziale Ökologie 77). ISOE – Institute for Social-Ecological Research. [https://doi.org/10.5281/zenodo.15535709](https://doi.org/10.5281/zenodo.15535709)

Vienni-Baptista, B., & Pohl, C. E. (2024). Exploring interdisciplinarity and transdisciplinarity as knowledge regimes: A heuristic tool for disentangling understandings in academia and policy. *Science, Technology, & Human Values*, *49*(6), 1309–1348. [https://doi.org/10.1177/01622439231216789](https://doi.org/10.1177/01622439231216789)

Wright, D., Masud, S., Moore, J., et al. (2026). What and whose knowledge? Measuring epistemic diversity in large language models. In H.-Y. Lee, S. Dev, J. J. Li, & D. Elliott (Eds.), *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing* (pp. 35186–35203). Association for Computational Linguistics. [https://doi.org/10.18653/2026.emnlp-main.1542](https://doi.org/10.18653/2026.emnlp-main.1542)

Xin, A., Liu, J., Yao, Z., et al. (2025). AtomR: Atomic operator-empowered large language models for heterogeneous knowledge reasoning. In *Proceedings of the 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining* (Vol. 2). Association for Computing Machinery. [https://doi.org/10.1145/3711896.3736849](https://doi.org/10.1145/3711896.3736849)