# Evaluating LLM-based Co-Production for Real-World Inter- and Transdisciplinary Projects

## Motivation
Inter- and transdisciplinary (ITD) projects draw on the heterogeneous knowledge, skills, and understandings of participants for co-production aimed at addressing complex societal challenges (Vienni-Baptista & Pohl, 2024). Because large language models (LLMs) can simulate heterogeneous knowledge reasoning (Xin et al., 2025), a key question is how capable they are of co-production in ITD projects. Current ITD research highlights opportunities for LLM-assisted co-production of common ITD outputs, such as boundary objects, research questions, and knowledge integration workflows (Keil & Stein, 2025). However, current ITD research lacks evaluation of LLM-based co-production across the problem and solution spaces of ITD projects. **Goal.** Addressing this gap, this project aims to evaluate the capability of LLMs for co-production across the problem and solution spaces of ITD projects in real-world settings. **Contribution.** In pursuit of this goal, this project contributes (i) insights into how LLMs perform in ITD co-production and (ii) a complement to quantitative evaluations of heterogeneity in LLMs (Wright et al., 2026).

## Methodology
To evaluate the capability of LLMs for co-production in ITD projects in real-world settings, this project qualitatively compares real-world co-production results of Phases 1 and 2 of the [DIAMOND project](https://csts.ethz.ch/research/diamond.html) with the co-production results of a dedicated multi-agent system simulating the real-world settings of the DIAMOND project.

## Set up agentic ITD collaboration and simulate DIMAMOND project

The simulation is in folder `sim-diamond` and requires Python 3.10+ and a Google Gemini API key.
From the repository root, run these commands in PowerShell:

```powershell
cd sim-diamond
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create a `.env` file in `sim-diamond` following schema:

```text
GEMINI_API_KEY=your_api_key_here
```

Then run the simulation of phase 1 of the DIAMOND project:

```powershell
python diamond_phase1_sim.py
```

The script calls the Gemini API and saves the generated report to `phase1_output.json`.
It also stores LangGraph checkpoints in `phase1_checkpoints.sqlite`.

## References
Keil, F., & Stein, M. (2025). *Opportunities and risks of using AI technologies in transdisciplinary research* (ISOE-Materialien Soziale Ökologie 77). ISOE – Institute for Social-Ecological Research. [https://doi.org/10.5281/zenodo.15535709](https://doi.org/10.5281/zenodo.15535709)

Vienni-Baptista, B., & Pohl, C. E. (2024). Exploring interdisciplinarity and transdisciplinarity as knowledge regimes: A heuristic tool for disentangling understandings in academia and policy. *Science, Technology, & Human Values*, *49*(6), 1309–1348. [https://doi.org/10.1177/01622439231216789](https://doi.org/10.1177/01622439231216789)

Wright, D., Masud, S., Moore, J., et al. (2026). What and whose knowledge? Measuring epistemic diversity in large language models. In H.-Y. Lee, S. Dev, J. J. Li, & D. Elliott (Eds.), *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing* (pp. 35186–35203). Association for Computational Linguistics. [https://doi.org/10.18653/2026.emnlp-main.1542](https://doi.org/10.18653/2026.emnlp-main.1542)

Xin, A., Liu, J., Yao, Z., et al. (2025). AtomR: Atomic operator-empowered large language models for heterogeneous knowledge reasoning. In *Proceedings of the 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining* (Vol. 2). Association for Computing Machinery. [https://doi.org/10.1145/3711896.3736849](https://doi.org/10.1145/3711896.3736849)