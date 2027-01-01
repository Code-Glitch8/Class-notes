# Chemical Equilibrium — Important Questions

> **Branch:** Physical Chemistry (Class 11 / JEE — Faisal Razaq Sir)  
> **Primary Sources:** `Chemical Equilibrium 1–6`, plus `Ionic Equilibrium 1 Class Notes.pdf` (`p13–p39`)

---

## A. Quick Revision & Formula Box
- $K_p = K_c(RT)^{\Delta n_g}$; pure solids/liquids have active mass $= 1$.
- Reverse $\to 1/K$; multiply eq by $n \to K^n$; add eqs $\to K_1 K_2$.
- van 't Hoff: $\ln K = -\frac{\Delta H^\circ}{RT} + \frac{\Delta S^\circ}{R}$ ($K$ depends **only on $T$**!).
- Vapour density: $\alpha = \frac{D - d}{(n-1)d}$.
- Inert gas: const $V \to$ **no shift**; const $P \to$ shifts to **more gas moles**.

---

## B. Important & Conceptual Questions (Exceptions, Traps & Numericals)

### Q1 — Heterogeneous Solid Equilibrium ($\mathrm{NH_4HS}$)
- **Branch / Chapter:** Physical Chemistry — Heterogeneous Equilibrium  
- **Source PDF:** `Chemistry/Physical Chemistry/Chemical Equilibrium/Chemical Equilibrium 06 Class Notes.pdf` | **Page:** `Page 6` *(also `L05 p31`; JEE Main 2021)*  
- **Concept tested:** Solid $\mathrm{NH_4HS}$ does **NOT** appear in $K_p$!  
- **Question:** $5.1\text{ g}$ solid $\mathrm{NH_4HS}$ ($M=51$) is placed in an evacuated $2\text{ L}$ flask at $27^\circ\text{C}$; $20\%$ decomposes ($\mathrm{NH_4HS(s) \rightleftharpoons NH_3(g) + H_2S(g)}$). Find $K_p$ ($\times 10^{-2}\text{ atm}^2$).  
- **Answer:** **6** (`0.06 atm²`)  
- **Explanation:** Initial $n = 0.1\text{ mol}$. At equilibrium, $n_{\mathrm{NH_3}} = n_{\mathrm{H_2S}} = 0.02\text{ mol}$. $p = \frac{nRT}{V} = \frac{0.02 \times 0.082 \times 300}{2} = 0.246\text{ atm}$. $K_p = p_{\mathrm{NH_3}}\cdot p_{\mathrm{H_2S}} = (0.246)^2 \approx \mathbf{0.06\text{ atm}^2}$.

### Q2 — Adding Extra Solid to Heterogeneous Equilibrium
- **Branch / Chapter:** Physical Chemistry — Le Chatelier's Principle *(in Ionic Eq L01!)*  
- **Source PDF:** `Chemistry/Physical Chemistry/Ionic Equilibrium/Ionic Equilibrium 1 Class Notes.pdf` | **Page:** `Page 20`  
- **Concept tested:** Active mass of a pure solid is constant ($=1$).  
- **Why confusing:** Students falsely think "adding reactant always shifts forward and raises $P$!"  
- **Question:** In $\mathrm{NH_4HS(s) \rightleftharpoons NH_3(g) + H_2S(g)}$ at equilibrium, more solid $\mathrm{NH_4HS}$ is added at constant $T, V$. What happens to $P_{\mathrm{NH_3}}$, $P_{\mathrm{H_2S}}$, and $P_{\text{total}}$?  
- **Answer:** **No effect on partial pressures or total pressure!**  
- **Explanation:** Since solid concentration/activity is constant and $K_p = p_{\mathrm{NH_3}} p_{\mathrm{H_2S}}$ depends only on $T$, adding more solid causes **zero shift**.

### Q3 — Extracting $\Delta S^\circ$ & $\Delta H^\circ$ from $\ln K$ vs $1/T$
- **Branch / Chapter:** Physical Chemistry — van 't Hoff Equation  
- **Source PDF:** `Chemistry/Physical Chemistry/Chemical Equilibrium/Chemical Equilibrium 4 Class Notes.pdf` | **Page:** `Page 4` *(also `L03 p25`)*  
- **Concept tested:** Matching $\ln K = \frac{\Delta S^\circ}{R} - \frac{\Delta H^\circ}{RT}$ term-by-term (with natural log $\ln$, **NOT** $\log_{10}$!).  
- **Question:** For $A \rightleftharpoons B$, $\ln K = 4.0 - \frac{2000}{T}$. Find $\Delta S^\circ$.  
- **Answer:** **$4R$** (Option A)  
- **Explanation:** Intercept $= \frac{\Delta S^\circ}{R} = 4.0 \implies \Delta S^\circ = \mathbf{4R}$ (independent of $T$!). *(Trap: multiplying by $2.303$ when the equation already uses $\log_e = \ln$!)*

### Q4 — Equilibrium Pressure Ratio ($2\mathrm{NOBr} \rightleftharpoons 2\mathrm{NO} + \mathrm{Br_2}$)
- **Branch / Chapter:** Physical Chemistry — $K_p$ & ICE Table  
- **Source PDF:** `Chemistry/Physical Chemistry/Chemical Equilibrium/Chemical Equilibrium 5 Class Notes.pdf` | **Page:** `Page 5` *(also `L04 p16`)*  
- **Concept tested:** Keeping exact stoichiometry $p_{\mathrm{NO}} = 2\,p_{\mathrm{Br_2}}$ and $p_{\mathrm{NOBr}} = P - 3\,p_{\mathrm{Br_2}}$!  
- **Question:** For $2\mathrm{NOBr(g) \rightleftharpoons 2NO(g) + Br_2(g)}$, if $p_{\mathrm{Br_2}} = \frac{P}{9}$ at equilibrium, find $K_p / P$.  
- **Answer:** **$\frac{1}{81}$** (Option B)  
- **Explanation:** $p_{\mathrm{Br_2}} = \frac{P}{9}$, $p_{\mathrm{NO}} = \frac{2P}{9}$, so $p_{\mathrm{NOBr}} = P - \frac{3P}{9} = \frac{6P}{9} = \frac{2P}{3}$. Therefore $K_p = \frac{(2P/9)^2(P/9)}{(2P/3)^2} = \frac{P}{81} \implies K_p / P = \mathbf{\frac{1}{81}}$!

### Q5 — Combining Multiple Equilibria
- **Branch / Chapter:** Physical Chemistry — Manipulating $K$  
- **Source PDF:** `Chemistry/Physical Chemistry/Chemical Equilibrium/Chemical Equilibrium 06 Class Notes.pdf` | **Page:** `Page 17` *(JEE 2008)*  
- **Concept tested:** Recognizing `(iii) = (i) + (ii)` $\implies$ multiply $K_1 K_2$!  
- **Question:** Given (i) $\mathrm{CO + H_2O \rightleftharpoons CO_2 + H_2}\;(K_1)$, (ii) $\mathrm{CH_4 + H_2O \rightleftharpoons CO + 3H_2}\;(K_2)$, (iii) $\mathrm{CH_4 + 2H_2O \rightleftharpoons CO_2 + 4H_2}\;(K_3)$, relate $K_1, K_2, K_3$.  
- **Answer:** **$K_3 = K_1 K_2$**  
- **Explanation:** Adding (i) and (ii) cancels $\mathrm{CO}$ and gives (iii) identically, so $K_3 = K_1 \cdot K_2$.

### Q6 — Degree of Dissociation from Vapour Density ($\mathrm{PCl_5}$)
- **Branch / Chapter:** Physical Chemistry — Vapour Density *(in Ionic Eq L01!)*  
- **Source PDF:** `Chemistry/Physical Chemistry/Ionic Equilibrium/Ionic Equilibrium 1 Class Notes.pdf` | **Page:** `Page 39` *(and `p38`)*  
- **Concept tested:** Using $\alpha = \frac{D - d}{(n-1)d}$ with $D = M_{\mathrm{PCl_5}}/2 = 104.25$ and $n = 2$.  
- **Question:** Vapour density of $\mathrm{PCl_5}$ drops from $104.25$ to $62$ at $230^\circ\text{C}$. Find $\alpha$.  
- **Answer:** **$\approx 0.68$ ($68\%$)**  
- **Explanation:** $\mathrm{PCl_5 \rightleftharpoons PCl_3 + Cl_2}$ has $n = 2$. $\alpha = \frac{104.25 - 62}{(2 - 1)\times 62} = \frac{42.25}{62} \approx \mathbf{0.68}$.

### Q7 — Pressure Effect on Ice $\rightleftharpoons$ Water
- **Branch / Chapter:** Physical Chemistry — Physical Equilibrium *(in Ionic Eq L01!)*  
- **Source PDF:** `Chemistry/Physical Chemistry/Ionic Equilibrium/Ionic Equilibrium 1 Class Notes.pdf` | **Page:** `Page 29`  
- **Concept tested:** Anomalous density of water (ice floats $\implies V_{\text{ice}} > V_{\text{water}}$)!  
- **Question:** When pressure is applied to $\mathrm{Ice \rightleftharpoons Water}$ at $0^\circ\text{C}$, what happens?  
- **Answer:** **More water is formed (ice melts)!** (Option C)  
- **Explanation:** Higher pressure shifts physical equilibrium toward the **lower-volume (denser)** phase — for water, that is the **liquid** phase! *(Opposite of almost every other substance like $\mathrm{CO_2}$!)*

### Q8 — Does $K_p$ vs $K_c$ Match Non-Zero $\Delta n_g$?
- **Branch / Chapter:** Physical Chemistry — $K_p$ vs $K_c$  
- **Source PDF:** `Chemistry/Physical Chemistry/Chemical Equilibrium/Chemical Equilibrium 2 Class Notes.pdf` | **Page:** `Page 11` *(JEE Main 2019, Shift-2)*  
- **Concept tested:** Spotting the **only** equilibrium with $\Delta n_g \ne 0$.  
- **Question:** For which equilibrium is $K_p \ne K_c$?  
  (A) $2\mathrm{C(s) + O_2(g) \rightleftharpoons 2CO(g)}$ · (B) $2\mathrm{HI(g) \rightleftharpoons H_2(g) + I_2(g)}$ · (C) $\mathrm{NO_2 + SO_2 \rightleftharpoons NO + SO_3}$ · (D) $2\mathrm{NO(g) \rightleftharpoons N_2(g) + O_2(g)}$.  
- **Answer:** **(A)** *(note: verify `(A)` stoichiometry on `p11` — $\mathrm{2C(s)+O_2(g)\rightleftharpoons 2CO(g)}$ has $\Delta n_g = 2 - 1 = +1 \ne 0$!)*  
- **Explanation:** Options B, C, D all have $\Delta n_g = 0$; in (A), solid C is ignored, so $\Delta n_g = 2 - 1 = +1 \implies K_p = K_c(RT) \ne K_c$!

---

## C. Quick Answer Key
`Q1: 6 (0.06 atm²)` · `Q2: No effect` · `Q3: 4R (A)` · `Q4: 1/81 (B)` · `Q5: K₃ = K₁K₂` · `Q6: 0.68` · `Q7: More water forms (C)` · `Q8: (A) (Δn_g = +1)`.
