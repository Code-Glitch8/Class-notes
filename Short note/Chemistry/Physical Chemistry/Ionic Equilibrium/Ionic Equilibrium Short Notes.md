# Ionic Equilibrium — Short Notes

> **Branch:** Physical Chemistry (Class 11 / JEE — Faisal Razaq Sir)  
> **Primary Source PDFs:** `Chemistry/Physical Chemistry/Ionic Equilibrium/Ionic Equilibrium 1–6` (6 lectures, 284 pages)  
> **Cross-chapter sources:**
> - `Ionic Equilibrium 1 Class Notes.pdf` (`p13–p39`) finishes **Chemical Equilibrium** (indexed under `Chemical Equilibrium`).
> - `Chemistry/Inorganic Chemistry/Redox Reactions/Redox Reaction 01  Class Notes.pdf` (`p2–p29`) covers **Solubility Product ($K_{sp}$), Ionic Product ($IP$), Selective Precipitation, Common-Ion Effect, and Buffer Solubility** — integrated here!

---

## 1. Acid–Base Concepts & Self-Ionization of Water ($K_w$)

**Sources:** `Ionic Equilibrium 2` (`p8–p17`), `Ionic Equilibrium 03` (`p8–p11`), `Ionic Equilibrium 4` (`p8–p11`)

- **Brønsted–Lowry conjugate pairs:** Differ by **exactly $1\text{ H}^+$** (add $\mathrm{H}^+$ $\to$ conjugate acid; remove $\mathrm{H}^+$ $\to$ conjugate base).
- **Lewis bases** donate an $e^-$ pair ($\mathrm{NH_3, H_2O, OH^-, Cl^-}$); **Lewis acids** accept an $e^-$ pair ($\mathrm{BF_3, AlCl_3, H^+, Ag^+}$). Species with **no lone pair / filled octet** like $\mathrm{CH_4}$ or $\mathrm{BF_3}$ cannot act as Lewis bases!
- **Temperature Effect on $K_w$ & Neutral pH (`IEQ 2 p13–p17`):**
  - Auto-ionization ($\mathrm{H_2O \rightleftharpoons H^+ + OH^-}$) is **endothermic**, so **$T \uparrow \implies K_w \uparrow \implies \text{pH}_{\text{neutral}} = \frac{1}{2}\text{p}K_w \downarrow$**!
  - At $25^\circ\text{C}$: $K_w = 10^{-14}$, neutral pH $= 7$.
  - At $T > 25^\circ\text{C}$ (e.g., $90^\circ\text{C}$): neutral pH **$< 7$** (so pH $= 6.8$ can be **basic** or **neutral** depending on $T$!).
  - At $T < 25^\circ\text{C}$: neutral pH **$> 7$** (so pH $= 7$ is **acidic**!).

---

## 2. pH Calculations (Strong, Ultra-Dilute & Weak Acids/Bases)

**Sources:** `Ionic Equilibrium 2` (`p23, p31`), `Ionic Equilibrium 03` (`p14–p41`), `Ionic Equilibrium 4` (`p12–p31`)

- **Strong acid/base:** $[\mathrm{H^+}] = C$ (or $n$-factor $\times C$ for $\mathrm{H_2SO_4, Ca(OH)_2, Mg(OH)_2}$).
  - **Ultra-dilute trap (`IEQ 2 p23`):** For **$10^{-8}\text{ M HCl}$**, **DO NOT write pH $= 8$!** Include water's $[\mathrm{H^+}]_w$: total $[\mathrm{H^+}] \approx 10^{-8} + 10^{-7} = 1.1\times 10^{-7} \implies \mathbf{\text{pH} \approx 6.96 < 7}$ (exact quadratic gives $1.05\times 10^{-7} \implies \mathbf{6.98}$)!
- **Weak monoprotic acid (Ostwald Dilution Law):**
  - $K_a = \dfrac{C\alpha^2}{1 - \alpha}$; if $\alpha \ll 1$: $[\mathrm{H^+}] = C\alpha = \sqrt{K_a C} \implies \mathbf{\text{pH} = \frac{1}{2}(\text{p}K_a - \log C)}$.
  - **Exact $\text{pH} - \text{p}K_a$ identity (`IEQ 03 p36`, `IEQ 5 p4`):** $K_a = [\mathrm{H^+}]\frac{\alpha}{1-\alpha} \implies \mathbf{\text{pH} - \text{p}K_a = \log\!\left(\frac{\alpha}{1 - \alpha}\right)}$!
- **Diprotic weak acid ($\mathrm{H_2SO_3, H_2S}$, `IEQ 03 p41`, `IEQ 4 p27–p28`):** If $K_{a1} \gg K_{a2}$, $[\mathrm{H^+}]$ comes almost entirely from Step 1, and **secondary anion $[\mathrm{A^{2-}}] \approx K_{a2}$** (independent of $C$!).

---

## 3. Salt Hydrolysis Master Table (`IEQ 5 p11–p18`)

| Salt Type | Example | Hydrolysis Constant $K_h$ | Degree $h$ | pH Formula (at $25^\circ\text{C}$) |
|---|---|---|---|---|
| **SA + SB** | $\mathrm{NaCl}$ | No hydrolysis | $0$ | **$7$** |
| **WA + SB** | $\mathrm{CH_3COONa, Ca(Lac)_2}$ | $K_w / K_a$ | $\sqrt{K_h / C}$ | $7 + \frac{1}{2}\text{p}K_a + \frac{1}{2}\log C$ (**$>7$**) |
| **SA + WB** | $\mathrm{NH_4Cl}$ | $K_w / K_b$ | $\sqrt{K_h / C}$ | $7 - \frac{1}{2}\text{p}K_b - \frac{1}{2}\log C$ (**$<7$**) |
| **WA + WB** | $\mathrm{CH_3COONH_4}$ | $K_w / (K_a K_b)$ | $\sqrt{K_h}$ (**indep. of $C$!**) | $7 + \frac{1}{2}\text{p}K_a - \frac{1}{2}\text{p}K_b$ (**indep. of $C$!**) |

- **Ion Concentration Trap (`IEQ 5 p18`):** In $0.005\text{ M Ca(Lactate)}_2$, the hydrolyzing anion concentration is **$C = 2 \times 0.005 = 0.01\text{ M}$**!

---

## 4. Buffer Solutions & Henderson–Hasselbalch Equations

**Sources:** `Ionic Equilibrium 5` (`p26–p30`), `Ionic Equilibrium 6` (`p13–p27`), `Redox Reaction 01` (`p20, p27`)

- **Acidic buffer:** Weak acid + its salt with SB (e.g., $\mathrm{CH_3COOH + CH_3COONa}$, **OR** partial neutralization: weak acid excess + strong base!):
  $$\text{pH} = \text{p}K_a + \log\frac{[\text{Conjugate base / Salt}]}{[\text{Acid}]}$$
- **Basic buffer:** Weak base + its salt with SA (e.g., $\mathrm{NH_4OH + NH_4Cl}$):
  $$\text{pOH} = \text{p}K_b + \log\frac{[\text{Conjugate acid / Salt}]}{[\text{Base}]}, \qquad \text{pH} = 14 - \text{pOH}$$
- **Maximum Buffer Capacity (`IEQ 6 p21–p22`):** Occurs when **$[\text{Salt}] = [\text{Acid}]$** (so $\text{pH} = \text{p}K_a$!). Effective range: $\text{p}K_a \pm 1$.
- **Salt Stoichiometry Trap (`IEQ 6 p16`):** $1\text{ mol (CH_3COO)_2Ba}$ produces **$2\text{ mol CH_3COO^-}$**! Use **[conjugate base]**, NOT raw molarity of divalent salt!
- **Adding strong acid/base to a buffer:** FIRST perform the **limiting-reagent neutralization** in moles (e.g., $\mathrm{HCl}$ converts $\mathrm{NH_3 \to NH_4^+}$), THEN plug updated mole ratio into Henderson!

---

## 5. Solubility Product ($K_{sp}$), Common-Ion & Selective Precipitation

**Sources:** `Ionic Equilibrium 6` (`p30–p34`), `Redox Reaction 01  Class Notes.pdf` (`p7–p29`)

- For $A_x B_y(s) \rightleftharpoons x A^{y+} + y B^{x-}$ with molar solubility $S$ (mol/L):
  $$K_{sp} = (xS)^x (yS)^y = x^x y^y S^{x+y}$$
  - Common types: $AB \to S^2$ · $AB_2 \to 4S^3$ · $AB_3 \to 27S^4$ · $A_3B_2 \to 108S^5$ · $\mathrm{Zr_3(PO_4)_4}\;(A_3B_4) \to 3^3\cdot 4^4 S^7 = \mathbf{6912 S^7}$ (`IEQ 6 p34`, `Redox 1 p26`)!
- **Ionic Product ($IP$) vs $K_{sp}$ (`Redox 1 p7`):**
  - $IP < K_{sp}$: unsaturated (no ppt / more dissolves) · $IP = K_{sp}$: saturated · **$IP > K_{sp}$: precipitation occurs!**
- **Common-Ion Effect:** Adding a soluble salt sharing an ion (e.g., $\mathrm{BaSO_4}$ in $0.1\text{ M K_2SO_4}$) sharply **decreases** solubility ($S' = K_{sp}/0.1$).
- **Selective Precipitation (`Redox 1 p8, p28`):** Compute the **minimum required precipitating-ion concentration** ($[\mathrm{Ag^+}]$ or $[\mathrm{OH^-}]$) for EACH salt separately using its stoichiometry! The salt requiring the **LOWEST** reagent concentration precipitates **FIRST**! *(Never compare raw $K_{sp}$ values when salt stoichiometries differ!)*
