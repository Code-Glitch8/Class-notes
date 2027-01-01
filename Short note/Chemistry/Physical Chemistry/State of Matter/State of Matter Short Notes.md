# State of Matter — Short Notes

> **Branch:** Physical Chemistry (Class 11 / JEE — Faisal Razaq Sir)  
> **Primary Source PDFs:** `Chemistry/Physical Chemistry/State of Matter/State of matter 01` through `05 Class Notes.pdf` (5 lectures, 167 pages)  
> **Cross-chapter spillover:** `Chemistry/Physical Chemistry/Thermodynamics/Thermodynamics 01 Class notes.pdf` (`p2–p21`) covers **Dalton's Law of Partial Pressures** and ideal-gas mixture PYQs — integrated here!  
> **Coverage note:** Only gas-law basics, Ideal Gas Equation, Gas Density, and Dalton's Law are covered in these 5 lectures + `Thermo L01` (kinetic molecular theory, real gases / van der Waals equation, and Graham's Law of effusion are **not** in the repository PDFs).

---

## 1. Physical States, Gas Parameters & Unit Conversions

**Sources:** `State of matter 01–02` (`L01 p5–p47`, `L02 p6–p22`)

- **IMF Order:** Solid $>$ Liquid $>$ Gas. **Intermolecular distance & expandability:** Gas $>$ Liquid $>$ Solid.
- **Particle motion:** Solid particles **vibrate about mean positions** (NOT stationary!); gas fills the entire container due to **random thermal motion**.
- **Pressure Conversions (critical!):**
  $$1\text{ atm} = 760\text{ mm Hg} = 760\text{ torr} = 1.01325 \times 10^5\text{ Pa (N/m}^2\text{)} = 1.01325\text{ bar}$$
  $$1\text{ bar} = 10^5\text{ Pa} \quad (\text{1 atm} \ne \text{1 bar exactly!})$$
- **Volume:** $1\text{ L} = 1\text{ dm}^3 = 10^{-3}\text{ m}^3 = 1000\text{ mL (cm}^3\text{)}$.
- **Temperature:** $T\text{ (K)} = t\text{ (}^\circ\text{C)} + 273.15$ (ALWAYS use **Kelvin** in gas laws!).
- **Gas constant $R$:** $0.0821\text{ L}\cdot\text{atm K}^{-1}\text{mol}^{-1} = 0.08314\text{ L}\cdot\text{bar K}^{-1}\text{mol}^{-1} = 8.314\text{ J K}^{-1}\text{mol}^{-1}$.

---

## 2. Classical Gas Laws & Ideal Gas Equation

**Sources:** `State of matter 02–05` (`L02 p25–p39`, `L03 p3–p19`, `L04 p3–p26`, `L05 p4–p22`)

| Law | Held Constant | Relation | Graph Term |
|---|---|---|---|
| **Boyle's Law** | $n,\; T$ | $P \propto 1/V \implies P_1 V_1 = P_2 V_2$ | **Isotherm** (hyperbola in $P\text{–}V$) |
| **Charles's Law** | $n,\; P$ | $V \propto T\text{ (K)} \implies V_1/T_1 = V_2/T_2$ | **Isobar** |
| **Gay-Lussac's Law** | $n,\; V$ | $P \propto T\text{ (K)} \implies P_1/T_1 = P_2/T_2$ | **Isochore** |
| **Avogadro's Law** | $T,\; P$ | $V \propto n$ | Equal $V$ $\implies$ equal moles |

- **Combined Gas Law / Equation of State:** $\dfrac{P_1 V_1}{n_1 T_1} = \dfrac{P_2 V_2}{n_2 T_2}$ · **$PV = nRT$**.
- **Gas Density & Molar Mass (`L04 p12`, `L05 p4`):**
  $$PM = dRT \implies d = \frac{PM}{RT} \qquad (d \text{ in g/L when } P \text{ in atm, } V \text{ in L!})$$
- **Open-Vessel Heating — Faisal's Rule (`L05 p9`):**
  When an open flask ($P, V$ constant) is heated from $T_1$ to $T_2$:
  $$n_1 T_1 = n_2 T_2 \implies \text{Fraction expelled} = \frac{n_1 - n_2}{n_1} = \mathbf{1 - \frac{T_1}{T_2}}$$
- **Balloon-Filling Trap (`L04 p23, p25`, `L05 p21`):** Always subtract the **cylinder's own leftover gas volume** at final pressure $P_{\text{atm}}$ (because gas stops flowing once $P_{\text{cyl}} = P_{\text{balloon}}$!).

---

## 3. Dalton's Law of Partial Pressures & Moist Gas

**Sources:** `State of matter 02 p39`, `State of matter 05 p11–p19`, `Thermodynamics 01 Class notes.pdf` (`p3–p21`)

- **Statement:** For a mixture of **non-reacting** gases in a rigid vessel at constant $T, V$:
  $$P_{\text{total}} = p_1 + p_2 + p_3 + \dots, \qquad p_i = \chi_i P_{\text{total}}$$
- **Where Dalton's Law FAILS (`Thermo 01 p7–p8`):** Any **reacting** gas mixture! (e.g., $\mathrm{NH_3 + HCl \to NH_4Cl(s)}$; $\mathrm{H_2 + Cl_2}$; $\mathrm{NO + O_2 \to NO_2}$; $\mathrm{SO_2 + O_2}$ in catalytic conditions.)
- **Connecting Zero-Volume Bulbs (`L05 p14`, `Thermo 01 p14`):** At constant $T$:
  $$P_{\text{final}} = \frac{\sum P_i V_i}{\sum V_i}$$
- **Moist Gas / Aqueous Tension (`L02 p39`, `L05 p18`):**
  $$P_{\text{moist}} = P_{\text{dry gas}} + P_{\text{H_2O (vapour)}}$$
  **CRITICAL TRAP:** Water vapour pressure (aqueous tension) depends **ONLY on temperature** — **NOT** on volume! When compressing/expanding a moist gas at constant $T$, **subtract $P_{\text{H_2O}}$ FIRST**, apply Boyle's Law ($P_1 V_1 = P_2 V_2$) to **$P_{\text{dry}}$ ONLY**, and **add $P_{\text{H_2O}}$ back** at the end!
