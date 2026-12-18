# Hierarchical Energy Systems and Cognitive-Resource Expansion
## A Conditional Stock-Flow Study of Stellar Industrialization

**ohhyeongeun — Cheongju University | Version 0.3.0 | 19 December 2026**

**Status:** AI-assisted/AI-generated exploratory research; not externally peer reviewed. Affiliation supplied by the submitter; no institutional endorsement is implied.
This English-language companion to the detailed Korean manuscript reports the same research, not a separate independent study.

### Abstract
A speculative civilization may employ distributed D–T fusion, hypothetical monopole-catalyzed conversion of matter, and stellar energy collection for large-scale light-driven transport. We distinguish physical limits from uncertain technology and investigate the material, financial and industrial constraints on stellar solar infrastructure. At 1 AU, assuming 30% net electrical efficiency and a 600 K effective radiator, with collector and radiator areal densities of 5 and 1 kg/m² respectively, a 10^24 W system requires approximately 1.275 × 10^22 kg of installed material. In an annual model with finite virgin resources, capital budgets, manufacturing throughput, construction-energy budgets and stellar flux limits, a conservative, intermediate and optimistic scenario produce 2.13 × 10^19, 2.20 × 10^24 and 1.78 × 10^24 W at the end of year 3600, respectively. The faster early expansion of the optimistic scenario depletes the finite virgin-material budget earlier and incurs more unrecovered replacement losses. Abstract arithmetic constraints and conservation relations are machine checked in Lean 4; the separate Python simulation passes its unit tests. Neither verification establishes empirical feasibility.

### 1. Physical and technological basis

D–T ignition experiments demonstrate target gain above unity, but net electrical output at plant scale and tritium self-sufficiency remain distinct requirements [1,2]. A fully reacted D–T fuel has a specific energy near 3.38 × 10^14 J/kg. Hypothetical magnetic monopoles might catalyze baryon-number-violating reactions in some theories [3–6]; their existence and usable power density have not been established. For net mass-to-electricity efficiency η, output P = η dm/dt c². At η = 0.5, 1 GW consumes 1.923 g per day, conditional on a mechanism that can achieve such conversion. A 1 TW unit would require approximately 1.33 × 10^22 nucleon-mass-equivalent events per second if half their rest energy were recovered. This is a reaction requirement, not a catalyst design or demonstrated efficiency.

Space solar transmission experiments, thermal theory of stellar radiation collection and lightsail radiation-pressure measurements provide relevant foundations [7–10,18]. They do not establish industrial-scale solar power, photon highways or a future completion date. An ideal nonrelativistic reflecting sail receiving optical power B experiences force 2B/c. Accelerating 10^12 kg/yr by 10 km/s with 50% supply-to-sail efficiency requires at least about 9.50 × 10^16 W on average, excluding deceleration and infrastructure.

### 2. Material and energy sizing

Let L = 3.828 × 10^26 W be the nominal solar luminosity [15], f the intercepted fraction, η_s the collection-to-net-output efficiency, and F = L/(4πr²) the irradiance at orbital radius r. Then P = η_s f L. The projected collector area is A_c = P/(η_s F). Under the conservative dissipative-load assumption that all captured radiation ultimately becomes heat within the system, A_r = P/(η_s εσT⁴) with effective emissivity ε and radiator temperature T. Installed mass M = ρ_c A_c + ρ_r A_r = μP; the illustrative parameters give μ = 0.0127484 kg/W.

| Net output W | Installed mass kg | Annual net energy J | Capital at 1 USD-equivalent/W |
|---:|---:|---:|---:|
| 10^16 | 1.275e14 | 3.156e23 | 1e16 |
| 10^20 | 1.275e18 | 3.156e27 | 1e20 |
| 10^24 | 1.275e22 | 3.156e31 | 1e24 |
| 1.1484e26 | 1.464e24 | 3.624e33 | 1.1484e26 |

Full capture at 30% efficiency is a conditional flux ceiling, not a practical engineering maximum. With an assumed finite budget equal to 10% of Mercury's mass [16], material constrains capacity to 2.589 × 10^24 W before replacement losses. This does not imply the ability or desirability of dismantling a planet. At 10^24 W, construction at an assumed 10^8 J/kg requires 1.275 × 10^30 J. Over 1500 years, installation alone averages 8.50 × 10^18 kg/yr (approximately 79,700 times UNEP's 2024 terrestrial material-extraction estimate [17]). Annual 1% retirement requires replacement production near 1.275 × 10^20 kg/yr. With 95% material recovery, continuing virgin material demand is still 6.37 × 10^18 kg/yr.

### 3. Economic envelope and stock-flow dynamics

The rounded 2026 anchors are 1.18 × 10^14 USD/yr of GDP and 3.2 × 10^12 W of electrical demand, based on the official 2025 estimates [19,22]. Monetary units are hypothetical constant-quality 2025-dollar equivalents; they are not future currency values. We assume Y_t = Y_0(1+g)^(t−2026), an aggregate investment share s=0.25 and aggregate capital depreciation δ_K=0.04. The illustrative aggregate capital stock obeys K_(t+1)=(1−δ_K)K_t+sY_t × 1 year, and K_0=3Y_0 × 1 year. The project investment ceiling aY_t is included within, never additional to, the aggregate investment share.

A project operating at beginning-of-year P_t retires D_t=δP_t. Its annual additions are constrained by the minimum of the monetary budget aY_t/κ, manufacturing capacity Q_t/μ, construction energy β(P_0+P_t)τ/(e_b μ), remaining virgin material plus recovered retired material (M_budget−U_t+ζμD_t)/μ, and stellar capacity headroom η_s L−(P_t−D_t). Annual steps use one-year amounts and τ=31,557,600 seconds. Then P_(t+1)=P_t−D_t+ΔP_t; U_(t+1)=U_t+max(0, μΔP_t−ζμD_t). The growth rate of manufacturing Q_t is a scenario parameter. The 2100 seed of 10^8 kg/yr is illustrative rather than empirically projected. No same-year production is credited to newly installed capital.

At κ=1, a 10^24 W project needs 10^24 USD-equivalent of installed capital—about 2.82 billion times the assumed initial aggregate capital stock. At 1% annual project retirement and a 3% annual GDP allocation, stable replacement alone requires GDP of at least 3.33 × 10^23 USD-equivalent per year, corresponding to conditional 1.39% annual compound growth from 2026 to 3600. It excludes support industries and all nonproject consumption.

### 4. Scenarios and results

| Scenario | GDP growth | Project share | USD-equivalent/W | Industry growth |
|---|---:|---:|---:|---:|
| Conservative | 1% | 1% | 3 | 1.2% |
| Intermediate | 2% | 3% | 1 | 2.5% |
| Optimistic | 3% | 8% | 0.1 | 4% |

| Result | Conservative | Intermediate | Optimistic |
|---|---:|---:|---:|
| First 10^24 W | 4506 | 3279 | 2851 |
| Solar output in 3600 W | 2.13e19 | 2.20e24 | 1.78e24 |
| Cumulative construction energy J | 4.97e25 | 1.27e31 | 2.29e31 |
| Cumulative project capex USD-equivalent | 1.17e20 | 9.93e24 | 1.80e24 |
| Cumulative virgin material kg | 2.83e17 | 3.301e22 | 3.301e22 |
| Binding constraint in 3600 | industry | material | material |

A 1.70% compound growth in electrical power for 1574 years is necessary to scale from 3.2 TW to 10^24 W, but not sufficient. In the intermediate case, reducing manufacturing growth from 2.5% to 1.5% reduces 3600 output to 1.59e21 W. Increasing mass intensity fivefold reduces output to 4.41e23 W and prevents the 10^24 W target by year 5000. A 1e21 W exogenous gift at year 3600 does not alter the conservative or intermediate solar outcomes when only construction energy is relaxed: other constraints bind. The gifted system's capital and fuel are not included in this sensitivity ledger. These are deterministic counterfactuals, not probabilistic forecasts or claims of empirically sustainable GDP growth. Aggregate real output needs an endogenous energy-, labor-, capital- and material-constrained production model in follow-up work.

### 5. Cognitive-resource bounds and verification

An illustrative index C = Σ_i N_i q_i v_i aggregates counts, task-specific relative performance and subjective or functional operating speed. It cannot establish moral status, consciousness or personal identity. For a hypothetical digital instance requiring p_d watts of total support power, N ≤ αP/p_d. The actual upper bound also includes computing, mass, cooling and bandwidth constraints. At α=0.1 and p_d=1 kW, a 10^24 W system supports at most 10^20 instances on an energy-only accounting basis. The brain connectome literature [11,12] does not justify the assumed per-instance power. Landauer's bound applies to logically irreversible bit erasures, not to units of thought [24].

Lean 4.19.0 verifies natural-number versions of the five-fold capacity bound, monotonicity of the abstract static cap, stock ceilings, resource conservation, budgets, per-instance power and stellar bounds, plus exact integer arithmetic examples. The proof source and compiler result are provided. Simultaneously, Python tests evaluate the numerical simulation's feasible allocations, mass and stellar caps and first-crossing dates. The Lean proofs do not establish fidelity of the continuous real-world model or a formal refinement from the Python code.

### 6. Limitations and research direction

The analysis is a conditional order-of-magnitude model. There is no demonstrated monopole power plant, no verified digital human consciousness, no validated cost function for a megastructure, and no evidence for 1574 years of constant GDP growth. The physical mass model excludes supply-chain inventories, specific minerals and separate computing, propulsion, extraction and settlement capital. It assumes ideal solar collection and effective thermal radiation; neither orbital shade nor radiative coupling between swarm elements is modeled. An English full-length venue-specific manuscript will require independent author and expert review, source checking and further empirical calibration. Future work should formulate material-specific multi-sector production constraints, solve investment and extraction jointly over time, explicitly model orbital logistics and cooling architectures, and extend Lean from exact discrete bounds to dimensional real-number models.

### References
The same numbered source list is used in the Korean manuscript.

1. Abu-Shawareb, H. et al. (2024). Achievement of Target Gain Larger than Unity in an Inertial Fusion Experiment. *Physical Review Letters* 132, 065102. [DOI](https://doi.org/10.1103/PhysRevLett.132.065102).
2. Meschini, S., Delaporte-Mathurin, R., Tynan, G. R., & Ferry, S. E. (2025). Impact of trapping on tritium self-sufficiency and tritium inventories in fusion power plant fuel cycles. *Nuclear Fusion* 65, 036010. [DOI](https://doi.org/10.1088/1741-4326/adacfa).
3. Callan, C. G. Jr. (1982). Dyon-fermion dynamics. *Physical Review D* 26, 2058. [DOI](https://doi.org/10.1103/PhysRevD.26.2058).
4. IceCube Collaboration (2014). Search for non-relativistic magnetic monopoles with IceCube. *European Physical Journal C*. [DOI](https://doi.org/10.1140/epjc/s10052-014-2938-8).
5. MoEDAL Collaboration (2024). MoEDAL Search in the CMS Beam Pipe for Magnetic Monopoles Produced via the Schwinger Effect. *Physical Review Letters* 133, 071803. [DOI](https://doi.org/10.1103/PhysRevLett.133.071803).
6. MoEDAL Collaboration (2025). Search for Highly Ionizing Particles in pp Collisions during LHC Run 2 Using the Full MoEDAL Detector. *Physical Review Letters* 134, 071802. [DOI](https://doi.org/10.1103/PhysRevLett.134.071802).
7. Caltech (2024). Space Solar Power Project Ends First In-Space Mission with Successes and Lessons. [Institutional report](https://www.caltech.edu/about/news/space-solar-power-project-ends-first-in-space-mission-with-successes-and-lessons).
8. Wright, J. T. (2023). Application of the Thermodynamics of Radiation to Dyson Spheres as Work Extractors and Computational Engines and Their Observational Consequences. *Astrophysical Journal* 956, 34. [DOI](https://doi.org/10.3847/1538-4357/acf44f).
9. Gao, R., Kelzenberg, M. D., & Atwater, H. A. (2024). Dynamically stable radiation pressure propulsion of flexible lightsails for interstellar exploration. *Nature Communications* 15, 4203. [DOI](https://doi.org/10.1038/s41467-024-47476-1).
10. Michaeli, L. et al. (2025). Direct radiation pressure measurements for lightsail membranes. *Nature Photonics* 19, 369–377. [DOI](https://doi.org/10.1038/s41566-024-01605-w).
11. Dorkenwald, S. et al. (2024). Neuronal wiring diagram of an adult brain. *Nature* 634, 124–138. [DOI](https://doi.org/10.1038/s41586-024-07558-y).
12. Sandberg, A., & Bostrom, N. (2008). Whole Brain Emulation: A Roadmap. Technical Report 2008-3, University of Oxford. [Repository](https://ora.ox.ac.uk/objects/uuid%3Aa6880196-34c7-47a0-80f1-74d32ab98788).
13. Romer, P. M. (1990). Endogenous Technological Change. *Journal of Political Economy* 98, S71–S102. [DOI](https://doi.org/10.1086/261725).
14. Acemoglu, D. (2025). The simple macroeconomics of AI. *Economic Policy* 40, 13–58. [DOI](https://doi.org/10.1093/epolic/eiae042).
15. NASA NSSDC. Sun Fact Sheet. [Data](https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html).
16. Canadian Space Agency. Mercury planet. [Data](https://www.csa-asc.gc.ca/eng/astronomy/solar-system/mercury.asp).
17. UNEP International Resource Panel (2024). Global Resources Outlook 2024, section 2.3.1. [Report](https://www.unep.org/en/publications/report/global-resources-outlook-2024).
18. Parkin, K. L. G. (2018). The Breakthrough Starshot system model. *Acta Astronautica* 152, 370–384. [DOI](https://doi.org/10.1016/j.actaastro.2018.08.035).
19. World Bank. GDP (current US$), World, 2025. [WDI NY.GDP.MKTP.CD](https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=1W).
20. World Bank. Gross fixed capital formation (current US$), World, 2024. [WDI: fixed capital](https://data.worldbank.org/indicator/NE.GDI.FTOT.CD?locations=1W).
21. IEA (2025). World Energy Investment 2025: executive summary. [Report](https://www.iea.org/reports/world-energy-investment-2025/executive-summary).
22. IEA (2026). Electricity Mid-Year Update 2026: executive summary. [Report](https://www.iea.org/reports/electricity-mid-year-update-2026/executive-summary).
23. IEA (2025). Energy and AI: executive summary. [Report](https://www.iea.org/reports/energy-and-ai/executive-summary).
24. Landauer, R. (1961). Irreversibility and heat generation in the computing process. *IBM Journal of Research and Development* 5, 183–191. [DOI](https://doi.org/10.1147/rd.53.0183).

**AI-use statement:** ChatGPT substantially contributed to literature discovery, scenario and model design, programming, numerical experiments, formal proof drafting and manuscript writing. The project was directed by the human submitter. Python tests and compilation of Lean 4.19.0 proofs were performed in the v0.2 research workflow; these checks do not establish physical validity or independent expert review. An anonymous contributor suggested the original energy-tier concept; private conversation text is not reproduced. Original manuscript and generated data: CC BY 4.0. Original code: Apache 2.0.
