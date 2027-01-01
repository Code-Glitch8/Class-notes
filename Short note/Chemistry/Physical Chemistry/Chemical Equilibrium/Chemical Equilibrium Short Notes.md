# Chemical Equilibrium — Short Notes

> **Branch:** Physical Chemistry (Class 11 / JEE — Faisal Razaq Sir)  
> **Primary Source PDFs:** `Chemistry/Physical Chemistry/Chemical Equilibrium/Chemical Equilibrium 1–6` (6 lectures, 234 pages)  
> **Cross-chapter sources:**
> - `Chemical Equilibrium 1 Class Notes.pdf` (`p4–p20`) finishes **Thermodynamics** (Gibbs, Kirchhoff, Zeroth/Third Law — indexed under `Thermodynamics`).
> - `Ionic Equilibrium 1 Class Notes.pdf` (`p13–p39`) covers **Le Chatelier's Principle, Physical Equilibrium & Vapour Density ($\alpha = \frac{D-d}{(n-1)d}$)** — integrated here!

---

## 1. Characteristics of Equilibrium & Law of Mass Action

**Sources:** `Chemical Equilibrium 1` (`p26–p29`), `Chemical Equilibrium 2`, `Ionic Equilibrium 1` (`p21`)

- At **dynamic equilibrium**: $r_f = r_b$ (rates equal — NOT necessarily concentrations equal!), macroscopic properties (P, T, color, conc) become constant.
- **Active mass:** concentration in $\text{mol/L}$ for gases & aqueous ions; **taken as unity (`1`) for pure solids & pure liquids** (adding extra solid $\mathrm{NH_4HS(s)}$ or $\mathrm{CaCO_3(s)}$ does **NOT** shift equilibrium or change pressure — `IEQ 1 p20`!).
- $K_c = \dfrac{k_f}{k_b} = \dfrac{[\text{C}]^c[\text{D}]^d}{[\text{A}]^a[\text{B}]^b}$ (for $aA + bB \rightleftharpoons cC + dD$).

---

## 2. $K_p$ vs $K_c$ & Algebraic Manipulation of $K$

**Sources:** `Chemical Equilibrium 2` (`p9–p41`), `Chemical Equilibrium 3` (`p4–p17`), `Chemical Equilibrium 06` (`p17–p18`)

$$K_p = K_c (RT)^{\Delta n_g}, \qquad \Delta n_g = (\text{gas moles products}) - (\text{gas moles reactants})$$
- **If $\Delta n_g = 0$** (e.g., $\mathrm{H_2(g) + I_2(g) \rightleftharpoons 2HI(g)}$): $K_p = K_c$ (and **pressure/volume change has zero effect**!).
- **Unit trap:** Use **$R = 0.0821\text{ L}\cdot\text{atm K}^{-1}\text{mol}^{-1}$** when $K_p$ is in $\text{atm}^{\Delta n_g}$ (or `0.08314` for bar)!
- **Manipulation Rules (apply to ANY $K$):**
  1. **Reverse** reaction $\implies K' = 1/K$.
  2. **Multiply** stoichiometric equation by $n$ $\implies K' = K^n$ *(NOT $nK$!)*.
  3. **Add** reactions (I + II) $\implies K_{\text{net}} = K_1 \cdot K_2$ *(multiply, don't add!)*.
  4. **Subtract** reactions (I − II) $\implies K_{\text{net}} = K_1 / K_2$.
- **Stepwise Complex Stability Constants (`CEQ 06 p18`):** $\beta_4 = K_1 K_2 K_3 K_4$.

---

## 3. Temperature Dependence — van 't Hoff Equation

**Sources:** `Chemical Equilibrium 3` (`p16–p25`), `Chemical Equilibrium 4` (`p4, p13`)

- **$K$ depends ONLY on temperature** (and stoichiometry written)! Catalyst, pressure, volume, and concentration **never** change $K$.
- **Differential & Integrated forms:**
  $$\ln K = -\frac{\Delta H^\circ}{RT} + \frac{\Delta S^\circ}{R}, \qquad \log_{10}\!\left(\frac{K_2}{K_1}\right) = \frac{\Delta H^\circ}{2.303 R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)$$
  - Plot of $\log_{10} K$ vs $1/T$: **straight line, slope $= -\dfrac{\Delta H^\circ}{2.303 R}$** (`CEQ 3 p18, p21`).
  - **Exothermic ($\Delta H < 0$):** $T \uparrow \implies K \downarrow$ (shifts backward).
  - **Endothermic ($\Delta H > 0$):** $T \uparrow \implies K \uparrow$ (shifts forward).

---

## 4. Degree of Dissociation ($\alpha$) & Vapour Density Relation

**Sources:** `Chemical Equilibrium 5` (`p14–p32`), `Chemical Equilibrium 06` (`p4–p10`), `Ionic Equilibrium 1` (`p33–p39`)

- $\alpha = \dfrac{\text{moles dissociated}}{\text{initial moles}}$ ($0 \le \alpha \le 1$).
- **Vapour Density Shortcut (`IEQ 1 p33–p39`):** For $A(g) \rightleftharpoons n\,B(g)$ (e.g., $\mathrm{PCl_5 \rightleftharpoons PCl_3 + Cl_2}$ has $n = 2$):
  $$\alpha = \frac{D - d}{(n - 1)d} = \frac{M_{\text{theo}} - M_{\text{obs}}}{(n - 1)M_{\text{obs}}}$$
  where $D$ = initial theoretical VD, $d$ = observed equilibrium VD ($D/d = \text{total eq mol} / \text{initial mol} = 1 + (n-1)\alpha$!).
- **Small-$\alpha$ approximation:** Valid only when $\alpha \ll 1$ (say $\alpha < 0.05$). **Always write total moles at equilibrium accurately** before inserting partial pressures $p_i = \frac{n_i}{n_{\text{total}}} P$!

---

## 5. Reaction Quotient ($Q$) & Le Chatelier's Principle

**Sources:** `Chemical Equilibrium 06` (`p24–p25`), `Ionic Equilibrium 1` (`p13–p29`)

- **$Q$ vs $K$:** $Q < K \implies$ forward · $Q = K \implies$ equilibrium · $Q > K \implies$ backward.
- **Le Chatelier Summary:**

| Disturbance | Direction of Shift | Note / Classic Trap |
|---|---|---|
| Add reactant / remove product | Forward | Adding pure **solid/liquid** $\implies$ **no shift!** |
| $P \uparrow$ (or $V \downarrow$) | Toward **fewer gas moles** ($\Delta n_g$ side) | For $\Delta n_g = 0$ $\implies$ **no shift**! |
| **Ice $\rightleftharpoons$ Water** ($P \uparrow$, `IEQ 1 p29`) | **Forward (more water melts!)** | Liquid water is **denser** (lower molar volume) than ice! |
| $T \uparrow$ | Toward **endothermic** direction | Changes the **value of $K$** itself! |
| Add **inert gas** at **const $V$** | **No shift!** | Partial pressures of reacting gases unchanged! |
| Add **inert gas** at **const $P$** | Toward **more gas moles** | Total volume increases $\implies$ acts like lowering $P$! |
| Add **catalyst** | **No shift!** | Speeds up $k_f$ and $k_b$ equally; equilibrium reached faster |
