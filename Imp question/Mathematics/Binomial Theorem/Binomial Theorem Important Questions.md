# Binomial Theorem — Important Questions

> **Subject:** Mathematics (Class 11 / JEE — TK Sir)  
> **Primary Sources:** `Mathematics/Binomial Theorem/Binomial theorem 1–8` (8 lectures, 353 pages)

---

## A. Important Concepts & Formulas Recap
- General term: $T_{r+1} = \binom{n}{r} x^{n-r} y^r$; middle term: $T_{n/2+1}$ (even $n$), $T_{(n+1)/2}, T_{(n+3)/2}$ (odd $n$).
- NGT index: $m = \frac{(n+1)|y|}{|x|+|y|}$ — if $m \in \mathbb{Z}$, **both** $T_m$ and $T_{m+1}$ tie!
- $I + f \pm f' = \text{EVEN}$: choose conjugate $f' \in (0, 1)$ strictly!
- $\sum r C_r = n 2^{n-1}$; $\sum r^2 C_r = n(n+1)2^{n-2}$; $\sum \frac{C_r}{r+1} = \frac{2^{n+1}-1}{n+1}$.
- Vandermonde: $\sum \binom{m}{r}\binom{n}{k-r} = \binom{m+n}{k}$; Hockey Stick: $\sum_{k=r}^n \binom{k}{r} = \binom{n+1}{r+1}$.
- Multinomial: $\frac{n!}{\alpha_1!\cdots\alpha_k!}x_1^{\alpha_1}\cdots x_k^{\alpha_k}$ with $\sum \alpha_i = n,\; \alpha_i \ge 0$.

---

## B. Important Questions (Diverse Concepts & Tricks)

1. **Q1 — Constant Term in a Product of Polynomial & Binomial**  
   **Topic:** General Term & Constant Term  
   **Source PDF:** `Mathematics/Binomial Theorem/Binomial theorem 2 _ Class Notes.pdf`  
   **Source page:** `Page 23` — *JEE Main 2024 (Apr-I)*  
   **Concept:** Collecting matching inverse powers ($x^0, x^{-1}, x^{-3}$) from the binomial factor.  
   **Question:** If the constant term in $(1 + 2x - 3x^3)\!\left(\frac{3}{2}x^2 - \frac{1}{3x}\right)^9$ is $p$, find $108p$.  
   **Answer:** **54**  
   **Solution:** In $\left(\frac{3}{2}x^2 - \frac{1}{3x}\right)^9$, power of $x$ is $18 - 3r$:
   - For $x^0$: $18 - 3r = 0 \implies r = 6$: $\binom{9}{6}\left(\frac{3}{2}\right)^3\left(-\frac{1}{3}\right)^6 = 84\cdot\frac{1}{8\cdot 27} = \frac{7}{18}$.
   - For $x^{-1}$: $18 - 3r = -1 \implies$ no integer $r$ (contributes $0$!).
   - For $x^{-3}$: $18 - 3r = -3 \implies r = 7$: $\binom{9}{7}\left(\frac{3}{2}\right)^2\left(-\frac{1}{3}\right)^7 = 36\cdot\frac{-1}{4\cdot 243} = -\frac{1}{27}$.
   - Total $p = 1\left(\frac{7}{18}\right) + 2(0) - 3\left(-\frac{1}{27}\right) = \frac{7}{18} + \frac{1}{9} = \frac{9}{18} = \frac{1}{2}$. Thus $108p = \mathbf{54}$.

2. **Q2 — High-Power Remainder via Binomial Expansion**  
   **Topic:** Remainders  
   **Source PDF:** `Mathematics/Binomial Theorem/Binomial theorem 3 _ Class Notes.pdf`  
   **Source page:** `Page 36` — *JEE Main 2024 (Jan-II)*  
   **Concept:** Expressing $64 = 63 + 1 \equiv 1 \pmod 9$.  
   **Question:** Find the remainder when $64^{32^{32}}$ is divided by $9$ *(and also $19^{200}+23^{200} \bmod 49$, `p36` JEE Main 2023)*.  
   **Answer:** **1** *(and **29** for $19^{200}+23^{200} \bmod 49$)*  
   **Solution:** $64^{32^{32}} = (1 + 63)^M = 1 + 63(\text{integer}) \equiv \mathbf{1} \pmod 9$!  
   *Bonus (`p36`, JEE Main 2023):* $19 = 21 - 2,\; 23 = 21 + 2$: $(21-2)^{200} + (21+2)^{200} \equiv 2(2^{200}) \pmod{49}$. Since $2^3 = 8 = 7+1$: $2^{200} = 4\cdot(1+7)^{66} \equiv 4(1 + 66\cdot 7) \equiv 4(1 + 3\cdot 7) = 88 \equiv 39 \pmod{49}$. Multiply by $2$: $78 \equiv \mathbf{29} \pmod{49}$!

3. **Q3 — Integral Part Parity ($I + f \pm f'$)**  
   **Topic:** GIF & Fractional Part  
   **Source PDF:** `Mathematics/Binomial Theorem/Binomial theorem 4 Class Notes.pdf`  
   **Source page:** `Page 14` — *JEE Main 2023 (Jan-II)*  
   **Concept:** Subtracting $(8\sqrt{3}-13)^{13}$ (since leading term is irrational!) to prove $I$ is **even**.  
   **Question:** Let $x = (8\sqrt{3} + 13)^{13}$ and $y = (7\sqrt{2} + 9)^9$. Compare the parities of $[x]$ and $[y]$.  
   **Answer:** **$[x] + [y]$ is even** (Option A; both $[x]$ and $[y]$ are **even**!)  
   **Solution:** Check $f' = (8\sqrt{3} - 13)^{13}$: since $8\sqrt{3} = \sqrt{192} \approx 13.86$, $0 < 8\sqrt{3} - 13 < 1 \implies f' \in (0, 1)$. Subtract: $I + f - f' = 2\big[\binom{13}{1}(8\sqrt{3})^{12}(13) + \dots\big] = \text{EVEN}$. Since $-1 < f - f' < 1$ and $f - f' \in \mathbb{Z}$, $f - f' = 0 \implies [x] = I$ is **even**! Similarly $(7\sqrt{2})^2 = 98, 9^2 = 81 \implies 0 < 7\sqrt{2} - 9 < 1$ and exponent $9$ is odd $\implies [y]$ is **even**! Wait: double-check Option A vs D (`p14` marks **Option A**: `[x]+[y] is even`! Note Option D says both odd, which is FALSE!).

4. **Q4 — Sum of Even/Odd Binomial Coefficients Identity**  
   **Topic:** Binomial Coefficient Properties  
   **Source PDF:** `Mathematics/Binomial Theorem/Binomial theorem 4 Class Notes.pdf`  
   **Source page:** `Page 24` — *JEE Main 2022 (Jul-II)*  
   **Concept:** Recognizing $2^{n-1}$ inside both brackets to trigger $(a+1)(a-1) + 1 = a^2$!  
   **Question:** If $1 + \left(2 + {}^{49}C_1 + {}^{49}C_2 + \dots + {}^{49}C_{49}\right)\left({}^{50}C_2 + {}^{50}C_4 + \dots + {}^{50}C_{50}\right) = 2^n \cdot m$ ($m$ odd), find $n + m$.  
   **Answer:** **99**  
   **Solution:** Since $\sum_{r=0}^{49} {}^{49}C_r = 2^{49}$ and ${}^{49}C_0 = 1$, the first bracket is $1 + 2^{49}$. Since $\sum_{\text{even}} {}^{50}C_r = 2^{49}$ and ${}^{50}C_0 = 1$, the second bracket is $2^{49} - 1$. Thus expression $= 1 + (2^{49}+1)(2^{49}-1) = 2^{98} \cdot 1$. Hence $n = 98,\; m = 1 \implies n + m = \mathbf{99}$.

5. **Q5 — Type-1 Squared Binomial Series**  
   **Topic:** Binomial Series (Type 1)  
   **Source PDF:** `Mathematics/Binomial Theorem/Binomial theorem 6 Class Notes.pdf`  
   **Source page:** `Page 4` — *JEE Main 2025 (April)*  
   **Concept:** Direct application of $\sum_{r=1}^n r^2 \binom{n}{r} = n(n+1)2^{n-2}$.  
   **Question:** If $1^2({}^{15}C_1) + 2^2({}^{15}C_2) + \dots + 15^2({}^{15}C_{15}) = 2^m \cdot 3^n \cdot 5^k$, find $m + n + k$.  
   **Answer:** **19**  
   **Solution:** Putting $n = 15$ gives $15 \times 16 \times 2^{13} = (3 \cdot 5) \cdot 2^4 \cdot 2^{13} = 2^{17} \cdot 3^1 \cdot 5^1$. Hence $m + n + k = 17 + 1 + 1 = \mathbf{19}$.

6. **Q6 — Vandermonde / Constant-Sum Product Trick**  
   **Topic:** Binomial Series Type-3(B)  
   **Source PDF:** `Mathematics/Binomial Theorem/Binomial theorem 6 Class Notes.pdf`  
   **Source page:** `Page 27` — *JEE Mains 2021 (March)*  
   **Concept:** TK Sir's "6 boys + 6 girls, pick 6" combinatorial shortcut!  
   **Question:** Evaluate $\sum_{r=0}^6 \left({}^6C_r \cdot {}^6C_{6-r}\right)$.  
   **Answer:** **924** (Option D)  
   **Solution:** Lower suffixes sum to constant $6$. Choosing $r$ from group A (6) and $6-r$ from group B (6) over all $r$ equals choosing $6$ from $12$: ${}^{12}C_6 = \frac{12\cdot 11\cdot 10\cdot 9\cdot 8\cdot 7}{720} = \mathbf{924}$.

7. **Q7 — Trinomial Coefficient Extraction**  
   **Topic:** Trinomial Theorem  
   **Source PDF:** `Mathematics/Binomial Theorem/Binomial theorem 8 Class Notes.pdf`  
   **Source page:** `Page 12` *(also `p10`)* — *JEE Mains 2023*  
   **Concept:** Solving non-negative integer constraints $\alpha_1+\alpha_2+\alpha_3=10$ and $\alpha_2+2\alpha_3=7$ systematically!  
   **Question:** Find the coefficient of $x^7$ in $(1 - x + 2x^3)^{10}$.  
   **Answer:** **960**  
   **Solution:** General term: $\frac{10!}{\alpha!\beta!\gamma!}(1)^\alpha(-1)^\beta(2)^\gamma x^{\beta + 3\gamma}$ with $\alpha+\beta+\gamma = 10$ and $\beta + 3\gamma = 7$:
   - $\gamma = 0 \implies (\alpha,\beta,\gamma)=(3,7,0)$: $-\frac{10!}{3!7!} = -120$.
   - $\gamma = 1 \implies (5,4,1)$: $+\frac{10!}{5!4!1!}(2) = +2520$.
   - $\gamma = 2 \implies (7,1,2)$: $-\frac{10!}{7!1!2!}(4) = -1440$.
   - Total $= -120 + 2520 - 1440 = \mathbf{960}$.

---

## C. Student-Trap Questions

| # | Topic | Source PDF & Page | Main Concept | Tricky Point & Common Wrong Approach | Correct Solution & Answer |
|---|---|---|---|---|---|
| T1 | Tied Greatest Terms ($m \in \mathbb{Z}$) | `Binomial theorem 3 _ Class Notes.pdf`, `p19` | NGT of $(3+2x)^{50}$ at $x=1/5$ | Computing $m = \frac{51(2/5)}{3+2/5} = 6$ and writing only $T_7$! | Since $m = 6 \in \mathbb{Z}$, **BOTH $T_6$ and $T_7$** are equal greatest terms! |
| T2 | Negative Remainder in Mod $d$ | `Binomial theorem 3 _ Class Notes.pdf`, `p30` | Fractional part of $4^{2022}/15$ | Leaving negative remainder or forgetting $4^{2022} = 4^2 \cdot (16)^{505} = 16(15+1)^{505}$. | $16(1+15k) \equiv 1 \pmod{15} \implies$ fractional part $= \mathbf{1/15}$ (Opt D)! |
| T3 | Wrong Subtraction vs Addition in $I+f$ | `Binomial theorem 4 Class Notes.pdf`, `p14` | $(8\sqrt{3}+13)^{13}$ parity | Blindly memorizing "$I$ is always odd" from $(2+\sqrt{3})^n$! | Here the **first** term $(8\sqrt{3})^{13}$ is irrational, so we **subtract** $f'$, giving **$I$ = EVEN**! |
| T4 | Missing ${}^{49}C_0$ or ${}^{50}C_0$ | `Binomial theorem 4 Class Notes.pdf`, `p24` | $2 + {}^{49}C_1 + \dots$ | Replacing $2 + {}^{49}C_1 + \dots$ with $2^{49}$ instead of $2^{49} + 1$. | Split $2 = 1 + 1 \implies (2^{49}+1)(2^{49}-1)+1 = 2^{98} \implies n+m = \mathbf{99}$! |
| T5 | Coefficient of $x^7$ when term is $2x^3$, not $2x^2$ | `Binomial theorem 8 Class Notes.pdf`, `p12` | Misreading exponent | Solving $\beta + 2\gamma = 7$ instead of $\beta + 3\gamma = 7$. | Triple-check powers in trinomial exponent equation: exact coeff $= \mathbf{960}$. |
| T6 | Hockey-Stick Starting Term | `Binomial theorem 7 _ Class Notes.pdf`, `p17` (JEE Main 2020) | $\sum_{r=0}^{20} {}^{50-r}C_6$ | Applying Vandermonde instead of Hockey Stick! | List terms: ${}^{30}C_6 + {}^{31}C_6 + \dots + {}^{50}C_6 = \big(\sum_{k=6}^{50} {}^{k}C_6\big) - \big(\sum_{k=6}^{29} {}^{k}C_6\big) = \mathbf{{}^{51}C_7 - {}^{30}C_7}$ (Opt C)! |

---

## D. Answer Key Summary
`Q1: 54` · `Q2: 1 (bonus: 29)` · `Q3: A ([x]+[y] even)` · `Q4: 99` · `Q5: 19` · `Q6: 924` · `Q7: 960` · `T1: T₆ and T₇` · `T2: 1/15` · `T3: both even` · `T4: 99` · `T5: 960` · `T6: ⁵¹C₇ - ³⁰C₇`.
