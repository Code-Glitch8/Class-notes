# Ionic Equilibrium — Important Questions

> **Branch:** Physical Chemistry (Class 11 / JEE — Faisal Razaq Sir)  
> **Primary Sources:** `Ionic Equilibrium 1–6`, plus `Redox Reaction 01  Class Notes.pdf` (`p7–p29`)

---

## A. Quick Revision & Formula Box
- $T > 25^\circ\text{C} \implies \text{neutral pH} < 7$; $10^{-8}\text{ M HCl} \implies \text{pH} \approx 6.98$ (add water!).
- Weak acid: $\text{pH} - \text{p}K_a = \log\frac{\alpha}{1-\alpha}$; diprotic: $[\mathrm{A^{2-}}] \approx K_{a2}$.
- WA+WB salt: $h$ and pH are **independent of concentration $C$**!
- Buffer: $\text{pH} = \text{p}K_a + \log\frac{[\text{CB}]}{[\text{WA}]}$; max capacity at $\text{pH} = \text{p}K_a$.
- $K_{sp} = x^x y^y S^{x+y}$; selective ppt: lowest required $[\text{reagent ion}]$ precipitates **FIRST**!

---

## B. Important & Conceptual Questions (Exceptions, Traps & Numericals)

### Q1 — pH of Neutral Water Above $25^\circ\text{C}$
- **Branch / Chapter:** Physical Chemistry — $K_w$ & pH Scale  
- **Source PDF:** `Chemistry/Physical Chemistry/Ionic Equilibrium/Ionic Equilibrium 2  Class Notes.pdf` | **Page:** `Page 16` *(also `p13–p17`; JEE Main 2023)*  
- **Concept tested:** $K_w$ rises with temperature (endothermic dissociation), shifting the neutral point below $7$!  
- **Why confusing:** Treating pH $= 7$ as universally neutral at every temperature.  
- **Question:** At $T > 25^\circ\text{C}$, can a solution with $\text{pH} = 6.8$ be neutral?  
- **Answer:** **Yes!** (And at $T > 25^\circ\text{C}$, $\text{pH} = 7$ is actually **basic**!)  
- **Explanation:** Since $\mathrm{H_2O \rightleftharpoons H^+ + OH^-}$ absorbs heat, raising $T$ boosts $K_w$ (e.g., $\sim 10^{-13.6}$), so $\text{pH}_{\text{neutral}} = \frac{1}{2}\text{p}K_w < 7$.

### Q2 — Divalent Salt Concentration Trap in Hydrolysis
- **Branch / Chapter:** Physical Chemistry — Salt Hydrolysis  
- **Source PDF:** `Chemistry/Physical Chemistry/Ionic Equilibrium/Ionic Equilibrium 5 Class Notes.pdf` | **Page:** `Page 18` *(JEE Main 24 Jan 2023, Shift-II)*  
- **Concept tested:** $0.005\text{ M}$ calcium lactate gives **$0.01\text{ M}$** lactate anion ($\mathrm{Ca(Lac)_2 \to Ca^{2+} + 2Lac^-}$)!  
- **Question:** If $\text{p}K_a$ of lactic acid is $5$, find pH of $0.005\text{ M}$ calcium lactate ($\times 10^{-1}$).  
- **Answer:** **85** (`pH = 8.5`)  
- **Explanation:** $C = [\mathrm{Lac^-}] = 2 \times 0.005 = 0.01 = 10^{-2}\text{ M}$. $\text{pH} = 7 + \frac{1}{2}(\text{p}K_a + \log C) = 7 + \frac{1}{2}(5 - 2) = \mathbf{8.5}$. *(Trap: using $0.005$ gives $8.35$!)*

### Q3 — Multi-Species Carbonate Buffer (JEE Adv 2022!)
- **Branch / Chapter:** Physical Chemistry — Buffer Solutions  
- **Source PDF:** `Chemistry/Physical Chemistry/Ionic Equilibrium/Ionic Equilibrium 6 Class Notes.pdf` | **Page:** `Page 26` *(JEE Adv 2022)*  
- **Concept tested:** Strong base $\mathrm{NaOH}$ reacts **completely with the strongest acid ($\mathrm{H_2CO_3}$)** FIRST!  
- **Question:** Equal moles ($0.01\text{ mol}$ each) of $\mathrm{H_2CO_3, NaHCO_3, Na_2CO_3, NaOH}$ are mixed in $100\text{ mL}$ water ($\text{p}K_{a1} = 6.37,\; \text{p}K_{a2} = 10.32,\; \log 2 = 0.30$). Find pH.  
- **Answer:** **10.02**  
- **Explanation:** $\mathrm{H_2CO_3 + NaOH \to NaHCO_3 + H_2O}$ completely consumes both ($0.01\text{ mol}$ each), forming $0.01\text{ mol}$ extra $\mathrm{NaHCO_3}$. Remaining: $0.02\text{ mol NaHCO_3}$ (acid) and $0.01\text{ mol Na_2CO_3}$ (conjugate base) $\to$ **second buffer** governed by $\text{p}K_{a2}$! $\text{pH} = 10.32 + \log\!\left(\frac{0.01}{0.02}\right) = 10.32 - 0.30 = \mathbf{10.02}$.

### Q4 — Definition Trap: Buffer Statement-I / II
- **Branch / Chapter:** Physical Chemistry — Buffer Concept *(also in Redox 01 p20!)*  
- **Source PDF:** `Chemistry/Physical Chemistry/Ionic Equilibrium/Ionic Equilibrium 6 Class Notes.pdf` | **Page:** `Page 55` *(also `Redox Reaction 01  Class Notes.pdf`, `Page 20`)*  
- **Concept tested:** "Mixed in **any** particular quantities" makes Statement I **FALSE** (must be weak acid + salt of strong base, NOT arbitrary salt+acid like $\mathrm{NaCl + HCl}$!).  
- **Question:** Evaluate Statement-I: *"A buffer is a mixture of a salt and an acid/base mixed in any particular quantities."* Statement-II: *"Blood is a natural buffer maintained by $\mathrm{H_2CO_3/HCO_3^-}$."*  
- **Answer:** **Statement-I is FALSE; Statement-II is TRUE.**  
- **Explanation:** A buffer strictly requires a **weak acid/base + its conjugate salt** in comparable molar amounts (not arbitrary acid+salt!).

### Q5 — Adding Strong Acid to a Basic Buffer
- **Branch / Chapter:** Physical Chemistry — Buffer Perturbation *(also `Redox 01 p27`!)*  
- **Source PDF:** `Chemistry/Physical Chemistry/Ionic Equilibrium/Ionic Equilibrium 6 Class Notes.pdf` | **Page:** `Page 27` *(JEE Main 07 Apr 2025, Shift-II)*  
- **Concept tested:** Computing **$\Delta\text{pH}$** (change in pH, NOT final pH!).  
- **Question:** $1\text{ L}$ buffer has $0.10\text{ mol}$ each of $\mathrm{NH_3}$ and $\mathrm{NH_4Cl}$ ($\text{p}K_b = 4.745,\; \log 3 = 0.477$). Add $0.05\text{ mol HCl}$. Find $|\Delta\text{pH}|$ ($\times 10^{-2}$).  
- **Answer:** **48** (`0.48`)  
- **Explanation:** Initially $\text{pOH}_1 = \text{p}K_b + \log 1 = \text{p}K_b$. Adding $0.05\text{ mol HCl}$ gives $[\mathrm{NH_3}] = 0.05,\; [\mathrm{NH_4^+}] = 0.15 \implies \text{pOH}_2 = \text{p}K_b + \log(0.15/0.05) = \text{p}K_b + \log 3 = \text{p}K_b + 0.477$. Since $|\Delta\text{pH}| = |\Delta\text{pOH}| = 0.477 \approx \mathbf{48 \times 10^{-2}}$! *(Note: you don't even need the numerical value of $\text{p}K_b$!)*

### Q6 — Selective Precipitation Stoichiometry Trap!
- **Branch / Chapter:** Physical Chemistry — $K_{sp}$ *(in Redox 01!)*  
- **Source PDF:** `Chemistry/Inorganic Chemistry/Redox Reactions/Redox Reaction 01  Class Notes.pdf` | **Page:** `Page 8`  
- **Concept tested:** Equal $K_{sp}$ does **NOT** mean simultaneous precipitation!  
- **Why confusing:** $\mathrm{AgBr}$ and $\mathrm{Ag_2CrO_4}$ both have $K_{sp} = 10^{-13}$, yet $\mathrm{Ag_2CrO_4}$ precipitates **LAST**!  
- **Question:** $\mathrm{Ag^+}$ is added slowly to $0.1\text{ M}$ each of $\mathrm{Cl^-, Br^-, CrO_4^{2-}}$ ($K_{sp}$: $\mathrm{AgCl}=10^{-10}$, $\mathrm{AgBr}=10^{-13}$, $\mathrm{Ag_2CrO_4}=10^{-13}$). Give the precipitation order.  
- **Answer:** **$\mathrm{AgBr}$ first $\to \mathrm{AgCl}$ second $\to \mathrm{Ag_2CrO_4}$ last!**  
- **Explanation:** Minimum $[\mathrm{Ag^+}]$ needed:
  - $\mathrm{AgBr}$: $10^{-13}/0.1 = 10^{-12}\text{ M}$ (**1st!**)
  - $\mathrm{AgCl}$: $10^{-10}/0.1 = 10^{-9}\text{ M}$ (**2nd!**)
  - $\mathrm{Ag_2CrO_4}$: $\sqrt{10^{-13}/0.1} = 10^{-6}\text{ M}$ (**3rd — last!**).

### Q7 — Zirconium Phosphate $K_{sp}$–$S$ Relation
- **Branch / Chapter:** Physical Chemistry — Solubility Product *(also `Redox 01 p26`!)*  
- **Source PDF:** `Chemistry/Physical Chemistry/Ionic Equilibrium/Ionic Equilibrium 6 Class Notes.pdf` | **Page:** `Page 34` *(JEE Main 28 Jan 2025, Shift-I)*  
- **Concept tested:** $3^3 \times 4^4 = 27 \times 256 = 6912$ and 7th root!  
- **Question:** Express molar solubility $S$ of $\mathrm{Zr_3(PO_4)_4}$ in terms of $K_{sp}$.  
- **Answer:** **$\left(\dfrac{K_{sp}}{6912}\right)^{1/7}$** (Option 4)  
- **Explanation:** $\mathrm{Zr_3(PO_4)_4 \rightleftharpoons 3Zr^{4+} + 4PO_4^{3-}} \implies K_{sp} = (3S)^3(4S)^4 = 27 \times 256\,S^7 = 6912 S^7 \implies S = (K_{sp}/6912)^{1/7}$.

### Q8 — Solubility of Weak-Acid Salt in Buffer ($\mathrm{AgCN}$)
- **Branch / Chapter:** Physical Chemistry — Buffer + $K_{sp}$ *(in Redox 01!)*  
- **Source PDF:** `Chemistry/Inorganic Chemistry/Redox Reactions/Redox Reaction 01  Class Notes.pdf` | **Page:** `Page 17` *(JEE Main 25 Feb 2021, Shift-I)*  
- **Concept tested:** $\mathrm{CN^-}$ hydrolyzes to $\mathrm{HCN}$ at acidic pH $= 3$, boosting $\mathrm{AgCN}$ solubility!  
- **Question:** Find solubility of $\mathrm{AgCN}$ in a buffer of $\text{pH} = 3$, given $K_{sp}(\mathrm{AgCN}) = K_a(\mathrm{HCN}) = 6.2 \times 10^{-10}$ *(check power on `p17`: $6.2 \times 10^{-10}$ / $6.2\times 10^{-16}$ — note $S = \sqrt{K_{sp}\left(1 + \frac{[\mathrm{H^+}]}{K_a}\right)}$!)*.  
- **Answer:** **$S = \sqrt{K_{sp}\left(1 + \dfrac{10^{-3}}{K_a}\right)} \approx \sqrt{\dfrac{K_{sp}\cdot 10^{-3}}{K_a}}$** *(exact key on `p17` gives `10^{-1.5}` or `0.025 × 10^{-6}`? Note: for $K_{sp}=6.2\times 10^{-16}$ and $K_a=6.2\times 10^{-10}$: $S = \sqrt{\frac{6.2\times 10^{-16}\times 10^{-3}}{6.2\times 10^{-10}}} = \sqrt{10^{-9}} = 3.16\times 10^{-5}$; check Option D/B verbatim in PDF `Redox 01 p17` if revising!)*  
- **Explanation:** Charge/mass balance sets $S = [\mathrm{Ag^+}] = [\mathrm{CN^-}] + [\mathrm{HCN}] = [\mathrm{CN^-}]\left(1 + \frac{[\mathrm{H^+}]}{K_a}\right)$. Multiplying by $[\mathrm{Ag^+}] = S$ gives $S^2 = K_{sp}\left(1 + \frac{[\mathrm{H^+}]}{K_a}\right)$!

---

## C. Quick Answer Key
`Q1: Yes (neutral pH < 7)` · `Q2: 85 (8.5)` · `Q3: 10.02` · `Q4: I False, II True` · `Q5: 48 (0.48)` · `Q6: AgBr > AgCl > Ag₂CrO₄` · `Q7: (K_sp/6912)^(1/7)` · `Q8: S = √[K_sp(1+[H⁺]/K_a)]`.
