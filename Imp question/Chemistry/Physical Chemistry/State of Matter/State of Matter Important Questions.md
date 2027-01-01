# State of Matter — Important Questions

> **Branch:** Physical Chemistry (Class 11 / JEE — Faisal Razaq Sir)  
> **Primary Sources:** `State of matter 01–05 Class Notes.pdf`, `Thermodynamics 01 Class notes.pdf` (`p3–p21`)

---

## A. Quick Revision & Formula Box
- $PV = nRT$; $PM = dRT$; $1\text{ bar} = 10^5\text{ Pa} \ne 1\text{ atm} = 1.013\times 10^5\text{ Pa}$.
- Open vessel heating ($P, V$ const): $n_1 T_1 = n_2 T_2$ (fraction left $= T_1/T_2$).
- Moist gas: **subtract aqueous tension $p_{\text{H_2O}}$ FIRST** before Boyle's law; add it back after!
- Dalton's law applies **ONLY to non-reacting gases** ($p_i = \chi_i P_{\text{total}}$).
- Connected bulbs ($T$ const): $P_f = \frac{\sum P_i V_i}{\sum V_i}$.

---

## B. Important & Conceptual Questions (Exceptions, Traps & Numericals)

### Q1 — Moist Gas Expansion Trap (Aqueous Tension!)
- **Branch / Chapter:** Physical Chemistry — State of Matter  
- **Source PDF:** `Chemistry/Physical Chemistry/State of Matter/State of matter 05 Class Notes.pdf` | **Page:** `Page 18` *(also `L02 p39`; JEE Main 25 July 2022, Shift-I)*  
- **Concept tested:** $P_{\text{H_2O}}$ stays constant at constant $T$ regardless of container volume!  
- **Why confusing:** Halving `4 atm` directly gives `2.0 atm` (`20 × 10⁻¹`) instead of `2.2 atm` (`22 × 10⁻¹`)!  
- **Question:** Pressure of a moist gas at $27^\circ\text{C}$ is $4\text{ atm}$ (vapour pressure of water $= 0.4\text{ atm}$). Container volume is doubled at constant $T$. Find the new moist-gas pressure ($\times 10^{-1}\text{ atm}$).  
- **Answer:** **22** (`2.2 atm`)  
- **Explanation:** $P_{\text{dry}, 1} = 4 - 0.4 = 3.6\text{ atm}$. Doubling $V$ halves $P_{\text{dry}}$: $P_{\text{dry}, 2} = 1.8\text{ atm}$. Add constant $P_{\text{H_2O}}$ back: $P_{\text{moist}, 2} = 1.8 + 0.4 = \mathbf{2.2\text{ atm}} = 22 \times 10^{-1}\text{ atm}$.

### Q2 — When Dalton's Law Fails
- **Branch / Chapter:** Physical Chemistry — Dalton's Law *(in Thermo L01!)*  
- **Source PDF:** `Chemistry/Physical Chemistry/Thermodynamics/Thermodynamics 01 Class notes.pdf` | **Page:** `Page 8` *(and `p7`)*  
- **Concept tested:** Detecting reacting gas pairs ($\mathrm{NH_3 + HCl \to NH_4Cl(s)}$).  
- **Why confusing:** Assuming all gas mixtures obey $P_{\text{tot}} = \sum p_i$.  
- **Question:** For which mixture does Dalton's Law of partial pressures **NOT** hold good?  
  (A) $\mathrm{H_2 + O_2 + CO_2}$ (room temp) · (B) $\mathrm{CH_4 + NH_3 + HCl}$ · (C) $\mathrm{N_2 + Ar + O_2}$ · (D) $\mathrm{N_2 + NH_3 + O_2}$.  
- **Answer:** **(B)**  
- **Explanation:** $\mathrm{NH_3(g)}$ and $\mathrm{HCl(g)}$ react instantly at room temperature to form solid white fumes of $\mathrm{NH_4Cl(s)}$, changing total moles and pressure!

### Q3 — Open-Flask Heating (Faisal's Rule)
- **Branch / Chapter:** Physical Chemistry — Ideal Gas Law  
- **Source PDF:** `Chemistry/Physical Chemistry/State of Matter/State of matter 05 Class Notes.pdf` | **Page:** `Page 9`  
- **Concept tested:** Using **Kelvin** temperatures ($300\text{ K} \to 750\text{ K}$), NOT Celsius!  
- **Question:** An open round-bottom flask at $27^\circ\text{C}$ is heated to $477^\circ\text{C}$ (`750 K`). What fraction of the original air bubbles out?  
- **Answer:** **$\frac{3}{5}$ (or $60\%$)** *(Note: verify $T_2$ on `L05 p9`: `n × 300 = n₂ × 750` -> `n₂ = 0.4 n` -> expelled `0.6 n = 3/5`, check `p9` OCR `200` vs `300` — $27+273=300$, OCR blurred `3` to `2` in `200` -> `3/5` vs `3/4` if $T_1=200$.)*  
- **Explanation:** Since $P, V$ are fixed: $n_1 T_1 = n_2 T_2 \implies$ fraction expelled $= \frac{T_2 - T_1}{T_2}$ (always convert $^\circ\text{C} \to \text{K}$!).

### Q4 — Movable Piston + Vapour Pressure Equilibrium
- **Branch / Chapter:** Physical Chemistry — Dalton's Law + Ideal Gas  
- **Source PDF:** `Chemistry/Physical Chemistry/State of Matter/State of matter 05 Class Notes.pdf` | **Page:** `Page 16` *(also `Thermo 01 p16`; JEE Adv 2011 Paper-1)*  
- **Concept tested:** Partial pressure of $\mathrm{He}$ is $P_{\text{ext}} - P_{\text{vap}} = 1 - 0.68 = 0.32\text{ atm}$, NOT $1\text{ atm}$!  
- **Question:** $0.1\text{ mol He}$ and $1.0\text{ mol}$ of an unknown liquid (vapour pressure $0.68\text{ atm}$ at $0^\circ\text{C}$) enter an evacuated vessel with a movable piston under $P_{\text{ext}} = 1\text{ atm}$ at $0^\circ\text{C}$. Find total volume (L).  
- **Answer:** **$\approx 7\text{ L}$**  
- **Explanation:** $P_{\mathrm{He}} = 1.00 - 0.68 = 0.32\text{ atm}$. Using $PV = nRT$ for $\mathrm{He}$ alone: $V = \frac{0.1 \times 0.0821 \times 273}{0.32} \approx \mathbf{7.0\text{ L}}$! *(Trap: inserting $n = 1.1\text{ mol}$ assumes all liquid evaporated — check: $1.0\text{ mol}$ would need $V = 22.4/0.68 \approx 33\text{ L} > 7\text{ L}$, so excess liquid stays condensed and $P_{\text{vap}}$ holds at $0.68\text{ atm}$!)*

### Q5 — Balloon-Filling Residual Gas Trap
- **Branch / Chapter:** Physical Chemistry — Equation of State  
- **Source PDF:** `Chemistry/Physical Chemistry/State of Matter/State of matter 05 Class Notes.pdf` | **Page:** `Page 21` *(also `L04 p25`; IIT-JEE 1987)*  
- **Concept tested:** Remembering the $2.82\text{ L}$ cylinder **cannot empty past $1\text{ atm}$**!  
- **Question:** Spherical balloons ($d = 21\text{ cm}$) are filled with $\mathrm{H_2}$ at NTP ($1\text{ atm}, 273\text{ K}$) from a $2.82\text{ L}$ cylinder at $20\text{ atm}, 27^\circ\text{C}$. How many balloons can be filled?  
- **Answer:** **10**  
- **Explanation:** Total $\mathrm{H_2}$ volume at NTP: $V_{\text{tot}} = \frac{20 \times 2.82 \times 273}{1 \times 300} = 51.32\text{ L}$. Subtract cylinder volume retained at $1\text{ atm}$: $V_{\text{avail}} = 51.32 - 2.82 = 48.5\text{ L}$. Each balloon ($r = 10.5\text{ cm}$): $V_b = \frac{4}{3}\pi(10.5)^3 \approx 4851\text{ cm}^3 = 4.85\text{ L}$. Count $= \frac{48.5}{4.85} = \mathbf{10}$!

### Q6 — Bar vs Atm Unit Trap in $PM = dRT$
- **Branch / Chapter:** Physical Chemistry — Gas Density & Ideal Gas  
- **Source PDF:** `Chemistry/Physical Chemistry/State of Matter/State of matter 05 Class Notes.pdf` | **Page:** `Page 22` *(also `L04 p26`; JEE Main 28 June 2022, Shift-II)*  
- **Concept tested:** Matching $R$ units (`0.08314 L·bar` vs `0.0821 L·atm`).  
- **Question:** $100\text{ g}$ of ideal gas fills $416\text{ L}$ at $27^\circ\text{C}$ and $1.5\text{ bar}$. Find molar mass (nearest integer).  
- **Answer:** **4 g/mol**  
- **Explanation:** $M = \frac{wRT}{PV} = \frac{100 \times 0.08314 \times 300}{1.5 \times 416} \approx \mathbf{4.0\text{ g/mol}}$!

### Q7 — Partial Pressure from Mass Ratio (Dalton's Law)
- **Branch / Chapter:** Physical Chemistry — Dalton's Law  
- **Source PDF:** `Chemistry/Physical Chemistry/State of Matter/State of matter 05 Class Notes.pdf` | **Page:** `Page 19` *(also `Thermo 01 p10`; JEE Main 31 Jan 2023, Shift-I)*  
- **Concept tested:** Converting masses to **moles** before calculating mole fraction $\chi_X$!  
- **Question:** Total pressure of non-reacting mixture $X$ ($0.6\text{ g}, M=20$) and $Y$ ($0.45\text{ g}, M=45$) is $740\text{ mm Hg}$. Find $p_X$.  
- **Answer:** **555 mm Hg**  
- **Explanation:** $n_X = 0.6/20 = 0.03\text{ mol}$; $n_Y = 0.45/45 = 0.01\text{ mol}$. $\chi_X = \frac{0.03}{0.04} = 0.75 \implies p_X = 0.75 \times 740 = \mathbf{555\text{ mm Hg}}$.

---

## C. Quick Answer Key
`Q1: 22 (2.2 atm)` · `Q2: (B)` · `Q3: 3/5 (check T₁ on L05 p9)` · `Q4: ~7 L` · `Q5: 10` · `Q6: 4 g/mol` · `Q7: 555 mm Hg`.
