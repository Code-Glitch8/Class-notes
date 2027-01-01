# Thermodynamics — Short Notes

> **Branch:** Physical Chemistry (Class 11 / JEE — Faisal Razaq Sir)  
> **Primary Source PDFs:** `Chemistry/Physical Chemistry/Thermodynamics/Thermodynamics 01` through `15` (15 lectures, 539 pages)  
> **Cross-chapter sources:**
> - `Thermodynamics 01 Class notes.pdf` (`p2–p21`) finishes **Dalton's Law** (indexed under `State of Matter`).
> - `Chemical Equilibrium 1 Class Notes.pdf` (`p4–p20`) finishes **Gibbs Free Energy ($\Delta G^\circ = -RT\ln K$), Kirchhoff's Equation, Zeroth Law & Third Law** — included here!

---

## 1. Fundamental Terms, Sign Conventions & Work

**Sources:** `Thermodynamics 02–05` (`L02 p3–p12`, `L03 p10–p24`, `L04 p9–p24`, `L05 p4–p31`)

- **Intensive properties** (independent of mass/size): $T, P$, density, viscosity, refractive index, molarity, molar heat capacity ($C_m$), **EMF ($E^\circ$)**, molar conductivity ($\Lambda_m$), $C_p/C_v$ (`L02 p3–p5`).
- **Extensive properties** (additive with mass): $m, V, U, H, S, G$, **heat capacity ($C$)**, **resistance ($R$)**, moles! *(Ratio of two extensive properties is intensive!)*
- **State functions** ($U, H, S, G, P, V, T$): depend only on initial & final states ($\oint dX = 0$). **Path functions** ($q, w$): depend on the path!
- **IUPAC Chemistry Sign Convention (`L03 p20` — CRITICAL, opposite to Physics!):**
  - Heat absorbed by system: $q > 0$ · Work done **ON** system (compression): **$w > 0$** · Work done **BY** system (expansion): **$w < 0$**!
  - **First Law (FLOT):** $\mathbf{\Delta U = q + w}$!
  - $w_{\text{irr}} = -P_{\text{ext}}(V_2 - V_1)$ · $w_{\text{rev}} = -\int P_{\text{gas}}\,dV$.

---

## 2. Enthalpy ($H$), Internal Energy ($U$) & Heat Capacities

**Sources:** `Thermodynamics 03–08` (`L03 p14–p19`, `L05 p8–p31`, `L06 p10–p29`, `L07 p9–p29`, `L08 p11–p40`)

- $H = U + PV \implies \Delta H = \Delta U + \Delta(PV)$.
- For reactions involving ideal gases at constant $T$: **$\Delta H = \Delta U + \Delta n_g RT$**, where **$\Delta n_g = (\text{gas mol products}) - (\text{gas mol reactants})$** *(exclude solids & liquids strictly!)*.
- **Ideal gas ALWAYS** (for ANY process!): $\Delta U = n C_{V,m}\Delta T$, $\Delta H = n C_{P,m}\Delta T$, $C_{P,m} - C_{V,m} = R$, $\gamma = C_P / C_V$ (mono $5/3$, di $7/5$, linear tri $7/5$, non-linear poly $4/3$).

### Ideal-Gas Process Summary Table (`L04 p14–p20`, `L06–L08`)

| Process | Condition | $w$ (Chemistry Convention!) | $q$ | $\Delta U$ & $\Delta H$ |
|---|---|---|---|---|
| **Isothermal Rev** | $\Delta T = 0$ | $-nRT\ln\frac{V_2}{V_1} = -nRT\ln\frac{P_1}{P_2}$ | $-w$ | $\Delta U = 0,\; \Delta H = 0$ |
| **Isothermal Free Exp** | $P_{\text{ext}} = 0$ | **$0$** | **$0$** | $\Delta U = 0,\; \Delta H = 0$ |
| **Isochoric** | $\Delta V = 0$ | **$0$** | $nC_V\Delta T = q_v$ | $\Delta U = q_v$ |
| **Isobaric** | $\Delta P = 0$ | $-P\Delta V = -nR\Delta T$ | $nC_P\Delta T = q_p$ | $\Delta H = q_p$ |
| **Adiabatic Rev** | $q = 0$, $PV^\gamma = c$ | $\dfrac{P_2V_2 - P_1V_1}{\gamma - 1} = nC_V\Delta T$ | **$0$** | $\Delta U = w$ |
| **Adiabatic Irrev** | $q = 0$, const $P_{\text{ext}}$ | $-P_{\text{ext}}(V_2 - V_1) = nC_V(T_2 - T_1)$ | **$0$** | Use to solve **$T_2$** (`L07 p29`, `L08 p22`)! |

- **$P\text{–}V$ Slope Trap (`L08 p11, p21`):** $\left|\text{slope}_{\text{adiabatic}}\right| = \gamma \left|\text{slope}_{\text{isothermal}}\right|$ (steeper!). In reversible expansion from same $(P_1, V_1)$ to $V_2$: $T_{\text{adia}} < T_{\text{iso}}$ and $|w_{\text{iso}}| > |w_{\text{adia}}|$!

---

## 3. Thermochemistry & Hess's Law

**Sources:** `Thermodynamics 09–13` (`L09 p22–p27`, `L10 p8–p39`, `L11 p4–p19`, `L12 p6–p32`, `L13 p4–p24`)

- **Standard reference states ($\Delta_f H^\circ = 0$, `L10 p8–p10`):** $\mathrm{C(graphite)}$ *(NOT diamond!)*, $\mathrm{S_8(rhombic)}$, $\mathrm{P_4(white)}$ *(NOT red!)*, $\mathrm{Br_2(l)}$, $\mathrm{I_2(s)}$, $\mathrm{Hg(l)}$, $\mathrm{H^+(aq)}$ (at $1\text{ bar}$).
- **Faisal's Rule — Master $\Delta_r H$ Formulas (`L10 p30`):**
  1. Using $\Delta_f H$: **$\sum \Delta_f H(\text{P}) - \sum \Delta_f H(\text{R})$**
  2. Using $\Delta_c H$ (combustion): **$\sum \Delta_c H(\text{R}) - \sum \Delta_c H(\text{P})$** *(REVERSED!)*
  3. Using **Bond Enthalpies (gaseous state only!)**: **$\sum BE(\text{R}) - \sum BE(\text{P})$** *(REVERSED!)*
- **Enthalpy of Neutralization (`L11 p15–p19`):** Strong acid + strong base $\to \mathbf{-57.3\text{ kJ/mol}}$ ($-13.7\text{ kcal/mol}$) of $\mathrm{H_2O}$ formed.
  - **Weak acid/base:** less exothermic (heat spent ionizing weak species: $\Delta H_{\text{ion}} = \Delta H_{\text{obs}} - (-57.3)$!).
  - **Exception — HF:** **More** exothermic ($\approx -68.6\text{ kJ/mol}$) due to high hydration enthalpy of $\mathrm{F^-}$!
- **Resonance Energy (`L13 p13–p14`):** $\text{RE} = |\Delta H_{\text{hydrog (exp)}} - \Delta H_{\text{hydrog (calc)}}|$ (or $\Delta_f H_{\text{exp}} - \Delta_f H_{\text{calc}}$).
- **Born–Haber Cycle (`L13 p22–p24`):** $\Delta_f H^\circ = \Delta_{\text{sub}}H + IE + \frac{1}{2}BDE + \Delta_{eg}H + \text{LE}$.
- **Kirchhoff's Equation (`Chem Eq 1 p14`):** $\Delta H_{T_2} - \Delta H_{T_1} = \Delta C_P (T_2 - T_1)$.

---

## 4. Second & Third Laws, Entropy ($S$) & Gibbs Free Energy ($G$)

**Sources:** `Thermodynamics 14–15` (`L14 p7–p31`, `L15 p15–p35`), `Chemical Equilibrium 1` (`p4–p20`)

- **Entropy change:**
  - General ideal gas: $\Delta S = nC_V\ln\frac{T_2}{T_1} + nR\ln\frac{V_2}{V_1} = nC_P\ln\frac{T_2}{T_1} - nR\ln\frac{P_2}{P_1}$.
  - Phase transition at equilibrium $T$: $\Delta S = \dfrac{\Delta_{\text{trans}}H}{T_{\text{trans}}}$ (`L15 p22–p35`).
- **Second Law:** $\Delta S_{\text{univ}} = \Delta S_{\text{sys}} + \Delta S_{\text{surr}} > 0$ (spontaneous), $= 0$ (equilibrium), $< 0$ (non-spontaneous).
- **Gibbs Free Energy:** $\mathbf{\Delta G = \Delta H - T\Delta S}$ (at const $T, P$): $\Delta G < 0$ spontaneous · $\Delta G = 0$ equilibrium · **$\Delta G^\circ = -RT\ln K = -2.303 RT\log_{10} K$** (`Chem Eq 1 p4, p7`).

| $\Delta H$ | $\Delta S$ | Spontaneity ($\Delta G = \Delta H - T\Delta S$) |
|---|---|---|
| $-$ | $+$ | Spontaneous at **all $T$** |
| $+$ | $-$ | Non-spontaneous at **all $T$** |
| $-$ | $-$ | Spontaneous at **low $T$** ($T < \Delta H / \Delta S$) |
| $+$ | $+$ | Spontaneous at **high $T$** ($T > \Delta H / \Delta S$) |

- **Third Law (`Chem Eq 1 p19–p20`):** Entropy of a **perfectly crystalline pure substance** approaches $0$ at $0\text{ K}$ *(fails for imperfect crystals / glasses / solid solutions like $\mathrm{CO, N_2O}$ with residual entropy!)*.
