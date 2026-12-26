---
title: "Hierarchical Energy Systems and Cognitive-Resource Expansion in Advanced Civilizations"
subtitle: "A Conditional Quantitative Analysis of Material, Capital, and Energy Constraints on Stellar Industry, with Formal Verification in Lean"
author: "ohhyeongeun (Cheongju University)"
date: "19 December 2026"
lang: en-US
documentclass: article
geometry: [a4paper, margin=21mm]
fontsize: 11pt
colorlinks: true
linkcolor: blue
urlcolor: blue
---

**Research status:** Public research working manuscript, version 0.3. This exploratory study was carried out substantially with generative AI and has not undergone independent peer review. The technology timelines are counterfactual scenarios, not predictions. The affiliation is supplied by the author and implies neither official institutional support nor endorsement.

## Abstract (Translated from Korean)

Assessing the growth potential of a highly advanced civilization solely by its energy output risks overlooking the interplay between material procurement, waste heat, equipment replacement, manufacturing capacity, and capital allocation. This study turns a speculative, layered setting into a conditional mathematical model: small-scale D–T fusion, hypothetical magnetic-monopole-catalyzed matter conversion for cities, and stellar solar power for a photon-propelled transport network. At 1 AU, assuming 30% net solar conversion efficiency, a 600 K effective radiator temperature, and collector and radiator areal masses of 5 and 1 kg/m², respectively, solar infrastructure delivering $10^{24}$ W of net output requires approximately $1.275\times10^{22}$ kg of equipment. Relative to present electricity consumption, this requires approximately 1.70% compound annual power growth over 1574 years. Assuming space industry starts in 2100, the annual model combines constraints on capital, industrial throughput, construction energy, virgin materials, and stellar radiation. By the end of 3600, net solar output in the conservative, intermediate, and optimistic scenarios is $2.13\times10^{19}$, $2.20\times10^{24}$, and $1.78\times10^{24}$ W, respectively. In the optimistic scenario, faster deployment does not guarantee higher eventual output because materials are finite and unrecovered replacement losses accumulate. Abstract results on conservation, intersecting constraints, bounds, and monotonicity were compiled in Lean 4, and separate numerical tests were run in Python. These conditional physical and economic estimates do not establish the feasibility of unproven technologies or the likelihood of the modeled dates.

**Keywords:** stellar industry; Dyson swarm; fusion power; magnetic monopoles; photon propulsion; cognitive resources; capital accumulation; formal verification

## English Abstract Supplied with the Source Manuscript

**Hierarchical energy systems and cognitive-resource expansion in advanced civilizations: a conditional stock-flow analysis with Lean verification.**
We model a speculative civilization combining distributed D–T fusion, hypothetical monopole-catalyzed matter conversion, and stellar solar power for photon-propelled transport. Our quantitative case focuses on solar infrastructure because monopole catalysis and whole-brain emulation have not been demonstrated. With a 30% net conversion efficiency at 1 AU, effective radiators at 600 K, and assumed areal masses of 5 and 1 kg/m² for collectors and radiators, respectively, $10^{24}$ W requires $1.275\times10^{22}$ kg of installed material. The required compound power growth relative to today's roughly 3.2 TW electricity demand is 1.70% per year through 3600. An annual stock-flow model imposes monetary, throughput, construction-energy, finite virgin-material, and stellar-flux constraints. Three illustrative scenarios yield 3600 solar outputs of $2.13\times10^{19}$, $2.20\times10^{24}$, and $1.78\times10^{24}$ W. Earlier deployment can lower late-horizon capacity because unrecovered retirement losses consume finite material. Lean 4 checks abstract bounds and conservation relations, and executable Python tests check numerical invariants. These conditional results are neither forecasts nor evidence of monopole energy technology or digital consciousness.

**Keywords:** stellar industry; Dyson swarm; energy economics; stock-flow model; resource constraints; formal verification

# 1. Research Objectives and Literature Review Method

This study asks three questions. First, what scale of power and physical capital would a civilization need by the 3600s if those years were taken as a transition point? Second, what growth trajectories remain possible when constraints on equipment, feedstocks, electricity, and financial capital apply simultaneously? Third, what conditional upper bound does that power imply for the number of cognitive agents that could be supported?

The original scenario's “gift technology” is treated as an exogenous technology introduced in the 3600s. The scenario does not establish that its providers exist, that faster-than-light communication is possible, that magnetic monopoles exist, or that human consciousness can be replicated. The year 3600 is 1574 years after 2026. We take the end-of-3600 state as the representative value.

The literature review is exploratory and narrative. It prioritizes public scholarly papers and institutional materials from 2024–2026, complemented by foundational theory and economics. Search topics included fusion ignition and tritium, monopole searches and catalysis, stellar radiation and heat rejection, lightsails, whole-brain emulation, material flows, and capital formation. Titles, relevant abstracts, and related information were checked via DOIs, publishers, or official institutional pages. We did not reanalyze all primary datasets or experimental results, or complete a systematic review.

## 1.1 Levels of Evidence

**Table 1.** Established evidence and unmet conditions by field. Source: works cited in the table.

| Field | Established knowledge and recent evidence | Conditions still unmet |
|:---|:---|:---|
| Fusion | NIF target gain above unity [1]; research on tritium inventories and trapping [2] | Plant-wide net electricity, sustained operation, and fuel self-sufficiency |
| Magnetic monopoles | Theoretical catalysis [3]; IceCube and MoEDAL searches [4–6] | Detection, reaction rates, recovery efficiencies, and economics remain unestablished |
| Space solar energy | SSPD-1 experiment [7]; thermodynamics of stellar radiation [8] | High-volume orbital manufacture and integrated generation, transmission, and servicing |
| Lightsails | 2024 flexible-sail stability model [9]; 2025 radiation-pressure experiment [10] | Optical, thermal, and operational demonstrations at transport scale |
| Whole-brain emulation | Fruit-fly brain connectome [11]; conceptual roadmap [12] | Evidence of reproducing function, memory, personality, and consciousness |
| Growth economics | Endogenous growth theory [13]; task-based AI productivity [14] | Empirical production functions and cost estimates for long-run space industry |

Physical admissibility, a successful experiment, and industrial scalability are different claims. Efficiencies, areal masses, growth rates, and recycling rates used here are falsifiable conditional inputs, not future measurements.

# 2. Layered Energy Model and Reaction Limits

## 2.1 Distributed Fusion

$$
{}^2\mathrm H+{}^3\mathrm H\rightarrow{}^4\mathrm{He}+n+17.6\ \mathrm{MeV}.
$$

The specific energy released per unit mass of fully reacted D–T fuel is approximately $e_f\approx3.38\times10^{14}\ \mathrm{J/kg}$. Net electric output is $P_f=\eta_f\dot m_f e_f$, where $\eta_f=0.40$ is an assumed future value allowing for auxiliary power and losses. Maintaining annual average outputs of 1 GW and 1 TW requires about 234 kg/yr and 234 t/yr of D–T fuel, respectively. These figures account only for consumed fuel. Tritium makes up about 60% of the fuel mass, so lithium breeding, neutron losses, radioactive inventory, shielding, and component replacement must be evaluated separately. Fusion electricity requires demonstrations of repeated ignition or long-duration plasma operation, energy recovery, and net electricity at the whole-plant level. [1,2]

## 2.2 Hypothetical Matter Converter

$$
P_m=\eta_m\dot m_m c^2,\qquad 0\leq\eta_m\leq1.
$$

Here $\eta_m$ is the product of the fraction of the feedstock rest mass released and the efficiency of recovering that energy as net electricity. $E=mc^2$ does not guarantee that rest energy can be extracted. Callan–Rubakov-type catalysis is model-dependent, and observational searches do not establish detection. [3–6] Let $N_M$ denote the number of catalysts, $r$ the average reaction rate per catalyst, and $E_r$ the recoverable energy per reaction; then $P_m\leq N_MrE_r$. Using the proton rest-energy ceiling of about $1.50\times10^{-10}$ J per reaction and assuming 50% recovery, 1 TW of electricity would require about $1.33\times10^{22}$ reactions per second. Without experimental estimates of reaction rates, catalyst availability, reaction products, recoverable energy, and uptime, the number of catalysts, construction cost, and development timeline cannot be estimated.

Rest-mass conversion assuming 50% net efficiency:

**Table 2.** Feedstock mass for matter conversion at 50% net efficiency. Source: author's calculation.

| Net output | Daily feedstock mass | Annual feedstock mass |
|---:|---:|---:|
| 1 GW | 1.923 g | 0.702 kg |
| 1 TW | 1.923 kg | 702 kg |
| 1 PW | 1.923 t | 702 t |
| 1 EW | 1,923 t | 702,251 t |

Compact generation in cities would not eliminate waste heat. Concentrating 1 TW of end-use and conversion heat in a small area would pose atmospheric, cooling, and ecological constraints. Urban scale and siting would need to be designed separately even if matter conversion were introduced.

## 2.3 Stellar Solar Power and Maximum Output

Let solar luminosity be $L=3.828\times10^{26}$ W [15], the capture fraction $f\in[0,1]$, and net efficiency $\eta_s\in[0,1]$. Then

$$
P_s=\eta_s f L\leq L.
$$

At 30% net efficiency, capturing 1% yields $1.1484\times10^{24}$ W, 10% yields $1.1484\times10^{25}$ W, and 100% yields $1.1484\times10^{26}$ W. Full capture is an idealized photon-interception scenario. It excludes orbital stability, mutual shading, optical thickness, and thermal interactions. Evaluating the work obtainable from stellar radiation also requires accounting for radiation entropy and temperature conditions. [8]

Civilization-wide output is $P=P_f+P_m+P_s$, but the same underlying energy supply must not be counted twice. Matter conversion is not an unlimited source either. Even if a nonrenewable fuel mass $M$ could be wholly consumed over a period $\tau$, its period-average output could not exceed $\eta_mMc^2/\tau$. “Maximum human power output” therefore cannot be a single finite number without specifying stellar luminosity, conversion limits, duration, available mass, and the system boundary.

# 3. Material Requirements and Heat Rejection for Stellar Infrastructure

## 3.1 Infrastructure Geometry and Mass

At orbital radius $r=1\ \mathrm{AU}=1.496\times10^{11}$ m, the solar irradiance at the collector is $F=L/(4\pi r^2)=1361.17$ W/m². Let $A_c$ be the effective collecting area projected toward the Sun.

$$
A_c=\frac{P_s}{\eta_s F}.
$$

We use a conservative thermal-load assumption that all collected radiation eventually turns into heat during conversion and final use. Useful beams or reflected radiation exported separately are not accounted for. Assuming space radiators shielded from direct starlight, an effective emissivity $\epsilon=0.9$, and operating temperature $T=600$ K,

$$
A_r=\frac{P_s/\eta_s}{\epsilon\sigma T^4},\qquad
M=\rho_c A_c+\rho_r A_r=\mu P_s.
$$

The collector areal mass $\rho_c$ is assumed to be 5 kg/m² and the radiator areal mass $\rho_r$ to be 1 kg/m² of effective emitting area. The resulting mass coefficient is $\mu=0.0127484$ kg/W, requiring about 78.4 W/kg of effective specific power. The 600 K radiator temperature is for high-temperature processes and does not imply that a 300 K computing device can be cooled with such a radiator. A heat pump would add a power requirement. Reducing the radiator temperature to 300 K increases the required radiator area sixteenfold and the total mass coefficient to 0.0203082 kg/W.

**Table 3.** Collector area, radiator area and installed mass by output. Source: author's calculation.

| Net output W | Collector area m² | Radiator area m² | Installed mass kg |
|---:|---:|---:|---:|
| $10^{16}$ | $2.45\times10^{13}$ | $5.04\times10^{12}$ | $1.27\times10^{14}$ |
| $10^{20}$ | $2.45\times10^{17}$ | $5.04\times10^{16}$ | $1.27\times10^{18}$ |
| $10^{24}$ | $2.45\times10^{21}$ | $5.04\times10^{20}$ | $1.27\times10^{22}$ |
| $1.1484\times10^{24}$ (1%) | $2.81\times10^{21}$ | $5.79\times10^{20}$ | $1.46\times10^{22}$ |
| $1.1484\times10^{26}$ (100%) | $2.81\times10^{23}$ | $5.79\times10^{22}$ | $1.46\times10^{24}$ |

Mercury's mass, $M_{Merc}=3.301\times10^{23}$ kg [16], serves only as a benchmark. With an **assumed** virgin-resource budget of 10% of Mercury's mass, the static ceiling is

$$
P_{\max}=\min(\eta_s L,M_{budget}/\mu) =2.589\times10^{24}\ \mathrm W.
$$

This output corresponds to capturing about 2.25% of the Sun's luminosity. It does not imply technology for dismantling a planet or that 10% of Mercury can actually be mined. The aggregate estimate is optimistic because it omits other potential mining targets, mineral-specific recovery rates, and capital requirements for metals, silicon, semiconductors, working fluids, and computing hardware. Capturing 100% would require about 4.44 Mercury masses under these infrastructure assumptions. Relative to the assumed resource budget, this implies a 44.4-fold resource expansion or at least a 44.4-fold reduction in mass per unit of net power. Moving closer to the star reduces collector area but makes thermal, structural, and orbital constraints more severe.

## 3.2 Construction and Maintenance Costs in Energy Units

We assume an aggregate energy cost for manufacture, transport, and assembly of $e_b=10^8$ J/kg. This is not a measured value for future orbital production. The model's minimum construction energy for $10^{24}$ W of capacity is $1.275\times10^{30}$ J. That is about 12.6 billion years of electricity at today's 3.2 TW rate. Once complete, the system would produce $3.156\times10^{31}$ J of net electricity per year before allocation to construction or other internal uses. The simple energy ratio is equivalent to about 14.8 days of generation, a **lower bound** meaningful only if mature capital and materials are available. It is not an actual energy-payback period accounting for end-to-end mining and transport yields, initial capital, maintenance, or waste heat.

With construction distributed evenly over 1500 years, the minimum mean installation mass is $8.50\times10^{18}$ kg/yr, about 79,700 times Earth's estimated 2024 material extraction of $1.066\times10^{14}$ kg/yr [17]. Maintaining $10^{24}$ W with 1% annual depreciation would require manufacturing, installing, and replacing $1.275\times10^{20}$ kg/yr. Even with 95% material recovery, new resources of $6.37\times10^{18}$ kg/yr would be needed. Recycling saves virgin material but still consumes remanufacturing energy and capital.

# 4. Photon-Propelled Highways and Allocation of Layered Power Supply

For an ideal, perfectly reflecting sail in the nonrelativistic regime, optical power $P_b$ produces thrust $F_b=2P_b/c$. To change the velocity of mass $m$ by $\Delta v$, the beam energy reaching the sail must satisfy $E_b\geq mc\Delta v/2$; with a net transmission and beam-capture efficiency $\eta_b$, at least $E_b/\eta_b$ must be supplied. If external beams provide both acceleration and deceleration, twice this minimum estimate is needed. For example, a single velocity increment of 10 km/s for $10^{12}$ kg of cargo per year, at 50% supply-to-sail efficiency, would require an average electrical supply of about $9.50\times10^{16}$ W, roughly 30,000 times current electricity consumption.

Modern experiments have measured radiation pressure on thin membranes [10], but do not establish large-scale transport. High-power beam stability, diffraction, large-optics costs, sail heating, route safety, deceleration and reuse, actual transit speeds, and transport demand require separate infrastructure accounts. Starshot system costing [18] is an example of conditional cost optimization, not a validated prediction of future prices.

**Illustrative allocation:** Of $10^{24}$ W in net output, 0.01% comes from fusion, 0.1% from matter conversion, and 99.89% from solar power. These shares are arbitrary, intended only to quantify the scenario's separation of energy sources by scale.

**Table 4.** Example allocation of power by source. Source: author's calculation.

| Source | Power W | Fuel or infrastructure requirement |
|---|---:|---|
| Distributed fusion | $10^{20}$ | D-T fuel $2.34\times10^{13}$ kg/yr |
| Urban matter conversion | $10^{21}$ | feedstock $7.02\times10^{11}$ kg/yr (hypothetical) |
| Stellar solar generation | $9.989\times10^{23}$ | solar equipment $1.273\times10^{22}$ kg |

Economic costs beyond fuel and infrastructure construction cannot yet be estimated for this portfolio. Computation, photon-powered transport, structural expansion, life support, and maintenance are electricity uses, separate from generation-source shares. A non-overlapping demand allocation requires $\alpha_c+\alpha_b+\alpha_{build}+\alpha_{life}+\alpha_{other}\leq1$. Earth's surface area, estimated from its radius, is about $5.10\times10^{14}$ m². For example, using and dissipating $10^{16}$ W on Earth would add about 19.6 W/m² on average. This does not establish a climate-safe threshold; it illustrates why such large power loads would need to be distributed into space.

# 5. Capital Accumulation and Allocation of Goods

## 5.1 Benchmarks and Capital Stock

We use the World Bank's 2025 nominal global GDP estimate of about US$118.35 trillion [19], 2024 gross fixed capital formation of about US$28.61 trillion [20], the IEA's projected 2025 energy investment of US$3.3 trillion [21], and 2025 electricity consumption of around 28,600 TWh [22]. At the beginning of 2026 the model rounds these benchmarks to $Y_0=1.18\times10^{14}$ USD/yr and $P_0=3.2\times10^{12}$ W. Electricity is not primary energy. Figures are assumed 2025-dollar equivalents per unit of infrastructure, not future nominal market dollars.

Given the assumed real GDP path $Y_t=Y_0(1+g)^{t-2026}$, gross investment share $s=0.25$, depreciation of general capital $\delta_K=0.04$, and initial capital $K_0=3Y_0\cdot1\mathrm{yr}$, capital is accounted for as

$$
K_{t+1}=(1-\delta_K)K_t+sY_t\cdot1\mathrm{yr}
$$

The initial capital-to-GDP ratio of three is an illustrative assumption, not an empirical estimate of world capital stock. Project investment $I^s_t\leq aY_t$ is included in total investment, rather than added on top. Endogenous technological change [13] and the task-level productivity effects of AI [14] matter but do not justify sustained growth over millennia.

The real GDP and space capital paths describe a financial envelope, not a production function or price equilibrium. Converting real production into dollar terms over long periods is uncertain, and higher modeled GDP does not by itself make physical production feasible.

## 5.2 Capital and Goods by Target

At the intermediate assumed future installed cost of $\kappa=1$ 2025-dollar-equivalent per watt, $10^{24}$ W entails generation capital of $K_s=\kappa P_s=10^{24}$ dollar-equivalent. This one-time capital requirement corresponds to roughly 8.47 billion years of today's annual global GDP, or 2.82 billion times the assumed present aggregate capital stock. These are distinct comparisons of stocks and flows and must be read accordingly.

Even construction over 1500 years, excluding replacement, averages $6.67\times10^{20}$ dollar-equivalent per year, about 5.65 million times present GDP. To maintain 1% annual replacement at the target while allocating 3% of annual GDP to the project requires

$$
Y\geq\frac{\delta_s\kappa P_s}{a}=3.333\times10^{23}\ \mathrm{USD/yr}.
$$

This is an approximate maintenance-only lower bound, with no net expansion. It is about 2.82 billion times present GDP, requiring about 1.39% compound annual real GDP growth over 1574 years. The estimate omits capital for consumer goods outside the infrastructure system, mining, computation, transportation, and swarm management. The intermediate 3% of GDP means a maximum of 12% of gross investment, which is set at 25% of GDP. The conservative 1% and optimistic 8% budgets correspond to 4% and 32% of gross investment, respectively. The balance of total investment and GDP remains for other capital and consumption, but no optimal allocation among specific goods can be determined without physical input–output data.

# 6. Dynamic Simulation

## 6.1 Reproducible Annual Model

Initial space solar output is set to zero. We assume that in 2100 space industry begins with the capacity to produce $10^8$ kg of finished equipment per year. This is not a development plan or a forecast. Define operating capacity at the previous year-end/current year-opening $P_t$, retirements during the year $D_t=\delta_sP_t$, new installations $\Delta P_t$, and cumulative use of virgin resources $U_t$. Annual manufacturing capacity is $Q_t=Q_{2100}(1+g_M)^{t-2100}$.

$$
\begin{aligned}
\Delta P_t&=\min\bigl(aY_t/\kappa,\ Q_t/\mu,\\
&\frac{\beta(P_0+P_t)\tau_y}{e_b\mu},\\
&\frac{M_{budget}-U_t+\zeta\mu D_t}{\mu},\\
&\eta_sL-(P_t-D_t)\bigr),\\
P_{t+1}&=P_t-D_t+\Delta P_t,\\
U_{t+1}&=U_t+\max(0,\mu\Delta P_t-\zeta\mu D_t).
\end{aligned}
$$

Here $\tau_y=31{,}557{,}600$ s/yr, $\beta=0.15$ is the fraction of generated power available for construction, and $\zeta=0.95$ is the recovery rate from retired equipment. Installation costs for the year are $\kappa\Delta P_t$, and construction energy is $e_b\mu\Delta P_t$. To maintain dimensional consistency, annual allocation $aY_t$ and production $Q_t$ are evaluated as the amounts of money and mass corresponding to one year. The Earth-based electricity baseline supports early deployment. Energy production is based on installed capacity at the start of the year; new facilities come online at year-end, so their generation is not counted in the year they are built.

The cumulative virgin extraction budget is fixed at 10% of Mercury's mass. As long as depreciation remains at 1% and recovery at 95%, virgin resources are depleted. Recovered materials not usable in the current year are not banked. Real logistics involve storage, multi-year construction, and servicing delays.

**Table 5.** Inputs of the three scenarios. Source: author's calculation.

| Input | Conservative | Intermediate | Optimistic |
|:---|---:|---:|---:|
| Annual real GDP growth | 1% | 2% | 3% |
| Project allocation ceiling as a share of GDP | 1% | 3% | 8% |
| Installed cost (dollar-equivalent/W) | 3 | 1 | 0.1 |
| Annual space manufacturing growth | 1.2% | 2.5% | 4% |
| Annual depreciation | 1% | 1% | 1% |
| Material recovery rate | 95% | 95% | 95% |

Scenario dates are not probabilities or statistical confidence intervals. The analysis compares deterministic conditional trajectories through 5000.

## 6.2 Results and Time to Reach Targets

**Table 6.** First year each output target is reached. Source: author's calculation.

| Output target | Conservative | Intermediate | Optimistic |
|:---|---:|---:|---:|
| $10^{16}$ W | 2958 | 2533 | 2382 |
| $10^{20}$ W | 3730 | 2906 | 2616 |
| $10^{24}$ W | 4506 | 3279 | 2851 |
| $1.1484\times10^{24}$ W | 4519 | 3285 | 2855 |
| $1.1484\times10^{25}$ W | Not reached | Not reached | Not reached |
| $1.1484\times10^{26}$ W | Not reached | Not reached | Not reached |

*Table: First year each output target is reached (CE, model evaluated through 5000). Sustaining it after that date is a separate question.*

![Conditional output trajectories and cumulative virgin material use. The plot marks year 3600 and the theoretical 100%-capture ceiling. Zero output before 2100 is displayed at a plot floor of $10^8$ W on the logarithmic axis.](../results/capacity_paths.png){width=78%}

**Table 7.** Scenario values at the end of 3600. Source: author's calculation.

| End-of-3600 value | Conservative | Intermediate | Optimistic |
|:---|---:|---:|---:|
| Solar output W | $2.13\times10^{19}$ | $2.20\times10^{24}$ | $1.78\times10^{24}$ |
| Installed mass kg | $2.71\times10^{17}$ | $2.81\times10^{22}$ | $2.27\times10^{22}$ |
| Cumulative virgin material kg | $2.83\times10^{17}$ | $3.30\times10^{22}$ | $3.30\times10^{22}$ |
| Cumulative installation energy J | $4.97\times10^{25}$ | $1.27\times10^{31}$ | $2.29\times10^{31}$ |
| Cumulative solar generation J | $5.60\times10^{28}$ | $2.44\times10^{34}$ | $5.11\times10^{34}$ |
| Cumulative investment (dollar-equivalent) | $1.17\times10^{20}$ | $9.93\times10^{24}$ | $1.80\times10^{24}$ |
| Generation capital (dollar-equivalent) | $6.39\times10^{19}$ | $2.20\times10^{24}$ | $1.78\times10^{23}$ |
| Current-year investment/GDP | 0.186% | 0.000516% | $8.92\times10^{-12}$% |
| Binding constraint | Manufacturing | Virgin material | Virgin material |

Under intermediate assumptions, annual GDP in 3600 is $4.06\times10^{27}$ dollar-equivalent, while total accounting capital is $1.73\times10^{28}$ dollar-equivalent, about $4.87\times10^{13}$ times the assumed initial aggregate capital stock. The conservative and optimistic assumptions yield aggregate capital growth factors of $1.07\times10^7$ and $1.97\times10^{20}$, respectively. These vast figures result mechanically from extrapolating exogenous exponential GDP growth for 1574 years, and are not independent forecasts of the real economy. Once materials are exhausted, realized project expenditure is lower than the allocation ceiling.

Through 5000, the intermediate scenario peaks at $2.54\times10^{24}$ W in 3317, while the optimistic scenario peaks at $2.56\times10^{24}$ W in 2875. Earlier installations in the optimistic scenario incur depreciation losses for longer before 3600. Without virgin material, 5% of retired equipment, or 0.05% of all installed mass per year, is unrecovered, reducing the fleet. Optimization should therefore consider attainment dates, long-term maintenance, and cumulative generation together rather than maximizing growth alone.

## 6.3 Sensitivity and Reverse Calculations

**Table 8.** Sensitivity of the intermediate scenario. Source: author's calculation.

| Change from intermediate scenario | 3600 output W | First attainment of $10^{24}$ W |
|:---|---:|---:|
| Baseline | $2.20\times10^{24}$ | 3279 |
| Space manufacturing starts in 2300 | $2.43\times10^{24}$ | 3479 |
| Manufacturing growth 1.5% | $1.59\times10^{21}$ | 4033 |
| Manufacturing growth 3.5% | $2.10\times10^{24}$ | 3180 |
| GDP growth 1% | $1.13\times10^{21}$ | 4282 |
| Tenfold installed cost | $2.22\times10^{24}$ | 3296 |
| Fivefold equipment mass coefficient | $4.41\times10^{23}$ | Not reached |
| Resource budget of 1% of Mercury’s mass | $2.10\times10^{23}$ | Not reached |
| No recycling | $9.39\times10^{22}$ | 3279 |
| 0.2% annual depreciation | $2.50\times10^{24}$ | 3269 |

The reversal in a fixed-year comparison reflects decisions that spend the material budget sooner. It does not imply that delayed construction is always optimal. The accumulated value of early generation must be weighed against maintenance and replacement losses. The CSV includes further one-variable tests, among them a 1% project budget and a hundredfold increase in manufacturing energy. We also model an exogenous technology supplying $10^{21}$ W continuously from 3600 in the conservative and intermediate cases. When this supply enters only as additional power allowed for construction, each scenario's 3600 solar output is unchanged because manufacturing throughput and virgin materials are the binding constraints. Generating assets and feedstock for the exogenous technology are outside the sensitivity-study boundary. This is not a system-wide appraisal. These tests measure local sensitivity to uncertain inputs. They do not estimate a distribution of inputs and cannot report probabilities of attainment.

Relative to 3.2 TW in 2026, reaching $10^{16},10^{20},10^{24},1.1484\times10^{26}$ W in 3600 requires compound annual output growth of 0.51%, 1.10%, 1.70%, and 2.00%, respectively. These are reverse-calculated compound rates and do not imply that equipment can be constructed. For example, starting at a manufacturing capacity of $10^8$ kg/yr in 2100, supplying the replacement requirement alone for $10^{24}$ W of equipment in 3600 requires about 1.88% compound annual manufacturing-capacity growth for 1500 years. The intermediate 2.5% exceeds that figure but is not empirically established for actual productivity or logistics.

# 7. Cognitive-Resource Support Limits

Whole-brain emulations, AI, and augmented humans cannot be reduced fully to a common measure of capability. An operational comparison metric can be defined as $C=\sum_iN_iq_iv_i$, where $N_i$ is the population of type $i$, $q_i$ its capability relative to a reference human across a chosen set of tasks, and $v_i$ its execution speed. The metric does not account for whether copies are independent, complementarity in collaboration, personal identity, welfare, or rights.

Define computing and maintenance power $P_c=\alpha_cP$, total support power per agent $p_d$, computing throughput $R$ and per-agent throughput requirement $r_d$, hardware mass $H$ and per-agent hardware mass $m_d$, cooling capacity $Q$ and per-agent heat load $h_d$, and total network bandwidth $B$ and per-agent communication demand $b_d$.

$$
N\leq\min\left(\frac{P_c}{p_d},\frac R{r_d},\frac H{m_d},\frac Q{h_d},\frac B{b_d}\right).
$$

The actual power requirements for human whole-brain emulation are unknown. If 10% of total net power is assigned to cognition and electrical power is the only constraint, the following bounds apply.

**Table 9.** Upper bound on digital agents by output. Source: author's calculation.

| Total net power | 100 W/agent | 1 kW/agent | 10 kW/agent |
|---:|---:|---:|---:|
| $10^{16}$ W | $10^{13}$ | $10^{12}$ | $10^{11}$ |
| $10^{20}$ W | $10^{17}$ | $10^{16}$ | $10^{15}$ |
| $10^{24}$ W | $10^{21}$ | $10^{20}$ | $10^{19}$ |
| $1.1484\times10^{26}$ W | $1.15\times10^{23}$ | $1.15\times10^{22}$ | $1.15\times10^{21}$ |

For example, under the intermediate scenario in 3600, electricity alone would limit the system to $2.20\times10^{20}$ computing agents at 1 kW per agent. This is not a count of humans, conscious beings, or actual intelligences. Contemporary data centers used 415 TWh in 2024 [23]. Large-scale AI use would require much more power, cooling, and computing infrastructure than exists now, but hardware quantities and capital multiples remain undetermined.

At 300 K, Landauer's thermodynamic lower bound for logically irreversible erasure of one bit [24] is $k_BT\ln2=2.871\times10^{-21}$ J. This is not an empirical estimate of the energy per operation of a given computer. An allotment of $10^{23}$ W would imply an ideal ceiling of about $3.48\times10^{43}$ bit erasures per second. Actual error correction, communication, memory, and speed constraints can be much stricter. The 2024 fruit-fly connectome [11] demonstrates progress in mapping neural connectivity; it does not establish whole-brain emulation or the reproduction of consciousness in humans. Signals between nodes 10 light-years apart take at least 10 years one way, so interstellar cognitive resources require independent operation and delayed information exchange.

# 8. Formal and Numerical Verification

We built a conservative, discrete model in natural-number units using only Lean 4.19.0's standard library (Std). We verified that an installation amount satisfying five separate constraints is at most their minimum, and conversely that this minimum satisfies each bound. We also verified monotonicity of the minimum under relaxed constraints, a combined bound on retained and newly installed capacity, material conservation with retirements and recycling, the virgin-resource budget, the per-agent energy constraint, and the stellar luminosity ceiling under bounds on efficiency and capture fraction. These are not proofs of laser experiments or magnetic-monopole physics.

Exact integer cross-multiplication with units verifies that at 50% efficiency, 1.920 g/day is insufficient and 1.930 g/day is sufficient for a 1 GW converter under the assumed model; that capturing 1% of solar luminosity at 30% efficiency yields $1.1484\times10^{24}$ W; and that a mass budget of 10% of Mercury's mass cannot support $3\times10^{24}$ W when equipment requires at least 12 g/W.

The verification file is `lean/Bounds.lean`. The Lean compiler returned exit code 0. The `#print axioms` output shows that results either use only standard Lean axioms or depend on no axioms. The development contains no custom axioms or unfinished proofs (`sorry`). We did not formalize real-valued physics, numerical rounding errors, or the correctness of continuous nonlinear optimization. The Python model passed five unit tests covering energy, material, and investment ceilings, time to targets, and the zero-material-budget case. The replication package provides the full annual CSV, source code, test results, and inputs.

# 9. Technology Roadmap, Empirical Economics, and Limitations

The following verification plan prioritizes measurable milestones, not calendar dates. Neither the dates nor the realization of all innovations are guaranteed or forecast.

**Table 10.** Validation targets by stage. Source: author's calculation.

| Stage | Required demonstration or target | Related research |
|:---|:---|:---|
| Present to 2100 (assumed) | Plant-level net energy and tritium self-sufficiency; orbital power transmission and durability | Develop experimental datasets for energy, costs, and resources |
| 2100 (assumed) | Space manufacturing of $10^8$ kg/yr | Physical supply chains, automation, material-specific yields, and initial investment |
| Stellar industry | Effective 78.4 W/kg, high-temperature heat rejection, 95% recovery | Joint production functions by material and system-mass estimates |
| Conditions in 3600 | $10^{24}$ W, virgin-resource supply, and replacement capacity | Dynamic optimization linking economic growth and energy reinvestment |
| Exogenous technology | Detect monopoles and verify catalysis rates and power recovery | Add a separate economic model only if demonstrated experimentally |
| Cognitive computation | Measure support power and evaluate function, tasks, and rights | Whole-brain emulation uncertainty and cooling and communication accounts |

Several limitations apply. First, modeled solar-infrastructure mass follows from geometry and heat-rejection assumptions but lacks industrial measurements of areal mass. The mass of real extraction, refining, transport, orbit-control, and computing systems could be higher. Second, GDP is exogenous; the model does not establish a two-way endogenous relationship in which available electricity and production factors constrain GDP. Third, monopoles and whole-brain emulation lack evidence on technological maturity, development probabilities, and timelines, so the main simulation models solar infrastructure only. Fourth, war, governance, technological disruptions, ecological constraints, and resource rights through 3600 were not projected. Fifth, a single dollar-equivalent measure cannot readily represent multiplier effects, changes in capital quality, labor, consumption, or inequality.

Future work should (I) link material-specific flows and heat to multisector input–output models; (II) calibrate energy, capital, intermediate inputs, and automated labor shares in production functions against data; (III) study optimal control with process-specific yields, recycling, and multi-year delays; (IV) model interstellar expansion by region as a function of light-speed and transport costs; and (V) extend Lean verification to real-valued inequalities, units, and continuous dynamics.

# 10. Conclusion

The existence of a hypothetical energy source and a civilization's capacity to use it are distinct questions. The conditional 3600s target of $10^{24}$ W calls for about 1.70% long-run compound growth from today's electricity baseline and for unprecedented expansion of infrastructure, industrial capacity, recycling, and capital. With a finite resource budget, available materials and depreciation may bind before stellar output does. This physical-economic conclusion does not depend on the unproven adoption of monopole-catalyzed conversion. The maximum scale of civilization is best expressed as a set of simultaneous constraints involving mass, capital, heat, time, transport, and cognitive resources, rather than as a single power figure.

**Data and code availability:** Included in the replication package. Original code: Apache 2.0. Manuscript and generated results: CC BY 4.0. ChatGPT was used substantially for literature searches, model design, coding, computation, proof development, and writing. This is a conditional model based on the user's research direction and does not claim independent human replication or peer review. The initial concept came from an anonymous contributor. Further expert assessment is needed.

In the revision of 26 December 2026, Claude (Anthropic) was used to check the bibliography, add table captions and restore a missing figure.

# References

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
