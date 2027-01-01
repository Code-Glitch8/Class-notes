# Sequence and Series — Important Questions

> **Subject:** Mathematics (Class 11 / JEE — TK Sir)  
> **Primary Sources:** `Mathematics/Sequence and Series/Sequence and Series 01–11`, `Assignment 03  Sequence and Series.pdf`

---

## A. Important Concepts & Formulas Recap
- $S_n = An^2 + Bn \iff$ AP with $a = A+B,\; d = 2A$. Sum ratio $\to$ term ratio: replace $n \to 2k-1$.
- Common terms of APs: $d_{\text{common}} = \operatorname{LCM}(d_1, d_2, \dots)$.
- $T_p, T_q, T_r$ of non-constant AP in GP $\implies r_{\text{GP}} = \frac{r-q}{q-p}$.
- Means: $\sum_{1}^n A_i = nA$, $\prod_{1}^n G_i = G^n$, $G^2 = AH$.
- AGP $S_\infty = \frac{a}{1-r} + \frac{dr}{(1-r)^2}$ ($|r|<1$).
- Factorizations: $r^4+r^2+1=(r^2+r+1)(r^2-r+1)$; $4r^4+1=(2r^2+2r+1)(2r^2-2r+1)$.
- AM–GM requires **strictly positive** terms, with equality iff all split parts are equal!

---

## B. Important Questions (Diverse Concepts & Tricks)

1. **Q1 — Recognizing AP from Quadratic Sum**  
   **Topic:** A.P. Sum Structure  
   **Source PDF:** `Mathematics/Sequence and Series/Sequence and Series 01 Class Notes.pdf`  
   **Source page:** `Page 17` — *JEE Mains 2026 (23 Jan, Shift-2)*  
   **Concept:** Instant identification of $S_n = \alpha n^2 + \beta n$ as an A.P.  
   **Question:** Let $\sum_{k=1}^n a_k = \alpha n^2 + \beta n$. If $a_{10} = 59$ and $a_6 = 7a_1$, find $\alpha + \beta$.  
   **Answer:** **5** (Option D)  
   **Solution:** Since $S_n$ is quadratic without a constant term, $\{a_k\}$ is an A.P. From $a + 5d = 7a \implies d = \frac{6a}{5}$. Putting into $a + 9d = 59 \implies a + \frac{54a}{5} = 59 \implies a = 5,\; d = 6$. Thus $S_n = \frac{n}{2}[10 + (n-1)6] = 3n^2 + 2n \implies \alpha = 3,\; \beta = 2 \implies \alpha + \beta = \mathbf{5}$. *(Super-shortcut: $\alpha + \beta = S_1 = a_1 = 5$ directly!!)*

2. **Q2 — Intersection of Three Infinite A.P.s**  
   **Topic:** Common Terms of A.P.s  
   **Source PDF:** `Mathematics/Sequence and Series/Sequence and Series 02 _ Class Notes.pdf`  
   **Source page:** `Page 14` *(solved on `L03 p8`)* — *JEE Adv 2019*  
   **Concept:** $d_{\text{common}} = \operatorname{LCM}(3, 5, 7)$!  
   **Question:** If $\text{AP}(1; 3) \cap \text{AP}(2; 5) \cap \text{AP}(3; 7) = \text{AP}(a; d)$, find $a + d$.  
   **Answer:** **157**  
   **Solution:** First find $\text{AP}(1;3) \cap \text{AP}(2;5)$: listing gives $7, 22, 37, 52, \dots = \text{AP}(7; 15)$ (since $\operatorname{LCM}(3,5)=15$). Now intersect $\text{AP}(7; 15)$ with $\text{AP}(3; 7)$: $7 + 15k \equiv 3 \pmod 7 \implies k \equiv 3 \pmod 7 \implies k = 3 \implies a = 7 + 45 = 52$. And $d = \operatorname{LCM}(3, 5, 7) = 105$. Thus $a + d = 52 + 105 = \mathbf{157}$.

3. **Q3 — Mixed AP–GP with Symmetric Variable Choice**  
   **Topic:** AP & GP Properties  
   **Source PDF:** `Mathematics/Sequence and Series/Sequence and Series 04 Class Notes.pdf`  
   **Source page:** `Page 9` — *JEE Mains 2026 (22 Jan, Shift-2)*  
   **Concept:** Choosing $a, b, c = A-D, A, A+D$ immediately collapses $a+b+c = 1 \implies b = 1/3$!  
   **Question:** Suppose $a, b, c$ are in A.P. and $a^2, 2b^2, c^2$ are in G.P. If $a < b < c$ and $a + b + c = 1$, find $9(a^2 + b^2 + c^2)$.  
   **Answer:** **9**  
   **Solution:** Let $a = \frac{1}{3} - D,\; b = \frac{1}{3},\; c = \frac{1}{3} + D$ ($D > 0$). GP condition: $(2b^2)^2 = a^2 c^2 \implies \frac{4}{81} = \left(\frac{1}{9} - D^2\right)^2 \implies \frac{1}{9} - D^2 = \pm\frac{2}{9}$. Since $D^2 > 0$, $\frac{1}{9} - D^2 = -\frac{2}{9} \implies D^2 = \frac{1}{3}$! Therefore $a^2 + b^2 + c^2 = 3b^2 + 2D^2 = 3\left(\frac{1}{9}\right) + 2\left(\frac{1}{3}\right) = 1 \implies 9(a^2 + b^2 + c^2) = \mathbf{9}$.

4. **Q4 — Sophie Germain Telescoping Sum**  
   **Topic:** Telescoping Series (Factorization)  
   **Source PDF:** `Mathematics/Sequence and Series/Sequence and Series 10 - Class Notes.pdf`  
   **Source page:** `Page 4` — *JEE Main 2025 (4 April)*  
   **Concept:** Factoring $r^4 + 3r^2 + 4$ or $1 + 3r^2 + r^4$ — verify exact denominator on `L10 p4`!  
   *Note:* `L10 p4` states `4r / (4 + 3r^2 + r^4)` = $\frac{4r}{(r^2+2)^2 - r^2} = \frac{4r}{(r^2+r+2)(r^2-r+2)}$. Wait — notice $(r^2+r+2)-(r^2-r+2) = 2r$, so $\frac{4r}{r^4+3r^2+4} = 2\left(\frac{1}{r^2-r+2} - \frac{1}{r^2+r+2}\right)$! Check with $f(r) = \frac{1}{r^2-r+2}$: $f(r+1) = \frac{1}{(r+1)^2 - (r+1) + 2} = \frac{1}{r^2+r+2}$! Exact!!  
   **Question:** If the sum of the first 20 terms of $\sum_{r=1}^{20} \frac{4r}{4 + 3r^2 + r^4}$ is $\frac{m}{n}$ (coprime), find $m + n$.  
   **Answer:** **421**  
   **Solution:** $S_{20} = 2\sum_{r=1}^{20}\left(\frac{1}{r^2-r+2} - \frac{1}{r^2+r+2}\right) = 2\left(\frac{1}{2} - \frac{1}{422}\right) = 1 - \frac{1}{211} = \frac{210}{211}$. Thus $m + n = 210 + 211 = \mathbf{421}$.

5. **Q5 — Trigonometric Secant Telescoping Sum**  
   **Topic:** Trig Telescoping  
   **Source PDF:** `Mathematics/Sequence and Series/Sequence and Series 10 - Class Notes.pdf`  
   **Source page:** `Page 20`  
   **Concept:** Writing $\sec r^\circ \sec(r+1)^\circ = \frac{1}{\sin 1^\circ}[\tan(r+1)^\circ - \tan r^\circ]$!  
   **Question:** Evaluate $\sum_{r=0}^{88} \sec r^\circ \sec(r+1)^\circ$.  
   **Answer:** **$\csc 1^\circ \cdot \cot 1^\circ$** (Wait: check options on `p20`: $\tan 89^\circ - \tan 0^\circ = \cot 1^\circ$, times $\frac{1}{\sin 1^\circ} = \csc 1^\circ \cot 1^\circ$, wait check Option B on `p20`: `cosec 1° · cot 1°` — OCR replaced `·` with `-`!).  
   **Solution:** $\sec r^\circ \sec(r+1)^\circ = \frac{\sin[(r+1)^\circ - r^\circ]}{\sin 1^\circ \cos r^\circ \cos(r+1)^\circ} = \csc 1^\circ[\tan(r+1)^\circ - \tan r^\circ]$. Telescoping from $r=0$ to $88$ yields $\csc 1^\circ(\tan 89^\circ - \tan 0^\circ) = \mathbf{\csc 1^\circ \cot 1^\circ}$ (Option B).

6. **Q6 — Weighted AM–GM Optimization**  
   **Topic:** Weighted AM–GM  
   **Source PDF:** `Mathematics/Sequence and Series/Sequence and Series 11 - Class Notes.pdf`  
   **Source page:** `Page 18` *(see also JEE Main 2023 on `p16`!)*  
   **Concept:** Splitting $\alpha = 7-x$ into $4$ equal parts $\alpha/4$ and $\beta = 2+x$ into $5$ equal parts $\beta/5$ so the sum is constant $9$!  
   **Question:** Find the maximum value of $(7 - x)^4(2 + x)^5$ for $x \in (-2, 7)$, and the value of $x$ where it occurs.  
   **Answer:** **$4^4 \cdot 5^5$ at $x = 3$**  
   **Solution:** Both factors are strictly positive on $(-2, 7)$. Apply AM–GM to $9$ positive numbers: four copies of $\frac{7-x}{4}$ and five copies of $\frac{2+x}{5}$:
   $$\frac{4\cdot\frac{7-x}{4} + 5\cdot\frac{2+x}{5}}{9} \ge \left[\left(\frac{7-x}{4}\right)^4\left(\frac{2+x}{5}\right)^5\right]^{1/9} \implies 1^9 \ge \frac{(7-x)^4(2+x)^5}{4^4\cdot 5^5}$$
   Equality iff $\frac{7-x}{4} = \frac{2+x}{5} \implies 35 - 5x = 8 + 4x \implies x = \mathbf{3}$.

7. **Q7 — Exponential Series Telescoping Sum**  
   **Topic:** Exponential Series  
   **Source PDF:** `Mathematics/Sequence and Series/Sequence and Series 11 - Class Notes.pdf`  
   **Source page:** `Page 36`  
   **Concept:** Splitting $\frac{k(k+1)}{k!}$ into recognizable $e$-series terms with alternating sign!  
   **Question:** Evaluate $\sum_{k=1}^{\infty} (-1)^{k+1}\frac{k(k+1)}{k!}$.  
   **Answer:** **$\frac{1}{e}$** (Option B)  
   **Solution:** Write $k(k+1) = k(k-1) + 2k$. Then $\frac{k(k+1)}{k!} = \frac{1}{(k-2)!} + \frac{2}{(k-1)!}$ (first term starts at $k=2$!).
   $$\sum_{k=2}^{\infty}\frac{(-1)^{k+1}}{(k-2)!} + 2\sum_{k=1}^{\infty}\frac{(-1)^{k+1}}{(k-1)!} = -\sum_{m=0}^{\infty}\frac{(-1)^m}{m!} + 2\sum_{j=0}^{\infty}\frac{(-1)^j}{j!} = -e^{-1} + 2e^{-1} = \mathbf{\frac{1}{e}}$$

---

## C. Student-Trap Questions

| # | Topic | Source PDF & Page | Main Concept | Tricky Point & Common Wrong Approach | Correct Solution & Answer |
|---|---|---|---|---|---|
| T1 | Negative $D^2$ Trap in Mixed AP–GP | `Sequence and Series 04 Class Notes.pdf`, `p9` | $\frac{1}{9} - D^2 = \pm\frac{2}{9}$ | Taking only the $+\frac{2}{9}$ root gives $D^2 = -\frac{1}{9}$ (impossible for real $a,b,c$!). | Choose $-\frac{2}{9} \implies D^2 = \frac{1}{3} \implies 9(a^2+b^2+c^2) = \mathbf{9}$! |
| T2 | Infinite GP Convergence | `Sequence and Series 05 Class Notes.pdf`, `p6` | $x = \sum (-1)^n\tan^{2n}\theta,\; y = \sum\cos^{2n}\theta$ | Using $\frac{1}{1+\tan^2\theta}$ without checking $|\tan^2\theta|<1$ (valid since $\theta \in (0,\pi/4)$!). | $x = \cos^2\theta$, $y = \csc^2\theta \implies \mathbf{x(1-y)}$? Check: $y = \frac{1}{1-\cos^2\theta} = \frac{1}{1-x} \implies \mathbf{y(1-x)=1}$ (Opt B)! |
| T3 | AM–GM Sign Trap | `Sequence and Series 11 - Class Notes.pdf`, `p3` | Roots of $x^3 - 6x^2 + px - 8 = 0$ are positive real | Missing that equality condition ($AM = GM$) forces all three roots equal! | Sum $= 6 \implies AM = 2$; product $= 8 \implies GM = 2$. Since $AM = GM$, all 3 roots $= 2 \implies p = 4+4+4 = \mathbf{12}$! |
| T4 | Shortcut for $\sum_{1}^n a_k = \alpha n^2+\beta n$ | `Sequence and Series 01 Class Notes.pdf`, `p17` | Finding $\alpha+\beta$ | Solving the whole quadratic $3n^2+2n$ when $S_1 = \alpha(1)^2 + \beta(1) = a_1$! | $\alpha+\beta = a_1 = \mathbf{5}$ in **1 line**! |
| T5 | Factorial Series Lower Limit | `Sequence and Series 11 - Class Notes.pdf`, `p36` | Starting index of $\frac{1}{(k-2)!}$ | Shifting index to $k=1$ gives $(-1)!$ (undefined!). | Separate the $k=1$ term ($2$) or split from $k=2$; exact sum $= \mathbf{1/e}$. |
| T6 | Triangle Sides in GP | `Sequence and Series 03 _ Class Notes.pdf`, `p18–p19` | Range of $r > 1$ for triangle sides $1, r, r^2$ | Applying $1 + r > r^2$ without remembering upper bound $\phi = \frac{1+\sqrt{5}}{2} \approx 1.618$! | $1 < r < \frac{1+\sqrt{5}}{2} \implies [r] = 1,\; [-r] = -2 \implies 3(1) + (-2) = \mathbf{1}$ (`p19`)! |

---

## D. Answer Key Summary
`Q1: 5` · `Q2: 157` · `Q3: 9` · `Q4: 421` · `Q5: cosec 1° · cot 1° (B)` · `Q6: 4^4·5^5 at x=3` · `Q7: 1/e` · `T1: 9` · `T2: y(1-x)=1` · `T3: 12` · `T4: 5` · `T5: 1/e` · `T6: 1`.
