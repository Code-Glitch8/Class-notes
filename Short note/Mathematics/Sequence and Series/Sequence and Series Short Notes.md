# Sequence and Series — Short Notes

> **Subject:** Mathematics (Class 11 / JEE — Arjuna JEE 2.0 2027, TK Sir)  
> **Primary Source PDFs:**
> - `Mathematics/Sequence and Series/Sequence and Series 01` through `11` (11 lectures, 463 pages)
> - `Mathematics/Sequence and Series/Assignment 03  Sequence and Series.pdf` (17 pages)  
> **Cross-chapter spillover:** TK Sir covered **Logarithmic Series** again at the start of `Complex Number-I 01 Class Notes.pdf` (`p2`) — summarized here as well!

---

## 1. Arithmetic Progression (A.P.) & Common Terms

**Sources:** `Sequence and Series 01–03` (`L01 p7–p26`, `L02 p3–p22`, `L03 p3–p14`)

- **General term & Sum:** $T_n = a + (n-1)d$; $S_n = \frac{n}{2}[2a + (n-1)d] = \frac{n}{2}(a + l)$.
- **Structural recognition (`L01 p17`):** A sequence is an A.P. iff $T_n = pn + q$ (linear in $n$, $d = p$) $\iff$ **$S_n = An^2 + Bn$** (pure quadratic in $n$ with **no constant term**, $d = 2A$, $T_1 = A + B$!).
  - *Trap:* If $S_n = An^2 + Bn + C$ ($C \ne 0$), only $T_2, T_3, \dots$ form an A.P.; find $T_1 = S_1$ separately!
- **Ratio of Sums $\to$ Ratio of Terms Trick (`L02 p20`):**
  If $\dfrac{S_n}{S'_n} = \dfrac{f(n)}{g(n)}$, replace **$n \to 2k - 1$** to get $\dfrac{T_k}{T'_k}$! *(Works in reverse: replace $k \to \frac{n+1}{2}$ to go from $T_k/T'_k$ to $S_n/S'_n$!)*
- **Symmetric selection of terms:**
  - 3 terms: $a-d,\; a,\; a+d$ · 4 terms: $a-3d,\; a-d,\; a+d,\; a+3d$ (common diff $= 2d$!) · 5 terms: $a-2d,\dots,a+2d$.
- **Common Terms of Two/More A.P.s (`L02 p11–p14`, `L03 p8`):**
  The common terms form a new A.P. with:
  - First term $a_{\text{common}} =$ first matching term (found by inspection).
  - Common difference **$d_{\text{common}} = \operatorname{LCM}(d_1, d_2, \dots)$**!
- **Equidistant Sum Property (`L03 p11, p13`):** $a_1 + a_n = a_2 + a_{n-1} = a_k + a_{n-k+1}$.

---

## 2. Geometric Progression (G.P.) & Harmonic Progression (H.P.)

**Sources:** `Sequence and Series 03–05` (`L03 p18–p22`, `L04 p3–p25`, `L05 p6–p31`)

- **G.P. Basics:** $T_n = ar^{n-1}$; $S_n = a\frac{r^n - 1}{r - 1}$ ($r \ne 1$; if **$r = 1$**, $S_n = na$ — classic exam trap!).
- **Infinite G.P.:** $S_\infty = \dfrac{a}{1 - r}$, **valid ONLY when $|r| < 1$**!
- **Symmetric selection:** 3 terms: $a/r,\; a,\; ar$ · 4 terms: $a/r^3,\; a/r,\; ar,\; ar^3$.
- **Equidistant Product Property (`L04 p21–p22`):** $a_1 a_n = a_2 a_{n-1} = a_k a_{n-k+1}$.
- **H.P. Rule (`L05 p25–p31`):** Non-zero terms $a_1, a_2, \dots$ are in H.P. iff $\frac{1}{a_1}, \frac{1}{a_2}, \dots$ are in A.P. **No term of an H.P. can be $0$**, and there is **no general formula for $S_n$ of an H.P.**!
  - If roots of $P(x) = 0$ are in H.P., substitute $x \to 1/t$ so the roots of $P(1/t) = 0$ are in A.P.!
- **Three Consecutive Terms in AP & GP Trick (`L03 p21–p22`):** If $p\text{-th}, q\text{-th}, r\text{-th}$ terms of a **non-constant A.P.** are in G.P., then the common ratio is simply **$r_{\text{GP}} = \dfrac{r - q}{q - p}$**! *(Check: $\frac{a+(q-1)d}{a+(p-1)d} = \frac{a+(r-1)d}{a+(q-1)d} \implies$ componendo–dividendo $\implies \frac{q-p}{r-q} = \frac{T_p}{T_q} \implies \frac{T_q}{T_p} = \frac{r-q}{q-p}$!)*

---

## 3. Insertion of Means (A.M., G.M., H.M.) & AGP

**Sources:** `Sequence and Series 05–07` (`L05 p34–p37`, `L06 p5–p28`, `L07 p4–p25`)

- **Between two positive numbers $a, b$:**
  - Single means: $A = \frac{a+b}{2}$, $G = \sqrt{ab}$, $H = \frac{2ab}{a+b}$; **$A, G, H$ are themselves in G.P. ($G^2 = AH$)** and **$A \ge G \ge H$** (`L06 p23`).
  - **$n$ A.M.s ($A_1, \dots, A_n$):** $d = \frac{b-a}{n+1}$; **SHORT TRICK (`L06 p11–p12`):** $\sum_{i=1}^n A_i = n\left(\frac{a+b}{2}\right) = nA$!
  - **$n$ G.M.s ($G_1, \dots, G_n$):** $r = (b/a)^{1/(n+1)}$; **SHORT TRICK (`L06 p8–p9`):** $\prod_{i=1}^n G_i = (\sqrt{ab})^n = G^n$!
  - **$n$ H.M.s ($H_1, \dots, H_n$):** $\sum_{i=1}^n \frac{1}{H_i} = n\left(\frac{1}{H}\right)$.
- **Arithmetico-Geometric Progression (AGP, `L06 p28`, `L07 p8`):**
  $$S_n = a + (a+d)r + \dots + [a+(n-1)d]r^{n-1} = \frac{a}{1-r} + \frac{dr(1-r^{n-1})}{(1-r)^2} - \frac{[a+(n-1)d]r^n}{1-r}$$
  $$S_\infty = \frac{a}{1-r} + \frac{dr}{(1-r)^2} \qquad (|r| < 1)$$
  *(Method is safer than memorizing: write $S$, write $rS$ shifted right by one term, subtract!)*

---

## 4. Sigma ($\Sigma$), Difference ($V_n$) & Telescoping Series

**Sources:** `Sequence and Series 08–10` (`L08 p5–p32`, `L09 p3–p28`, `L10 p3–p23`)

- **Standard sums (`L08 p5`):**
  $\sum_{r=1}^n r = \frac{n(n+1)}{2}$ · $\sum_{r=1}^n r^2 = \frac{n(n+1)(2n+1)}{6}$ · $\sum_{r=1}^n r^3 = \left[\frac{n(n+1)}{2}\right]^2$.
- **Difference Method / $V_n$ Method (`L08 p24, p32`, `L09 p20`):**
  - If 1st differences are in A.P. $\implies T_n = An^2 + Bn + C$ (quadratic).
  - If 1st differences are in G.P. (ratio $r$) $\implies T_n = A r^{n-1} + B$.
- **Telescoping Templates (`L09 p3–p28`, `L10 p3–p23`):**
  1. **Partial Fractions:** $\frac{1}{(a+(r-1)d)(a+rd)} = \frac{1}{d}\left(\frac{1}{a+(r-1)d} - \frac{1}{a+rd}\right)$.
  2. **Rationalization (`L09 p16–p17`):** $\frac{1}{\sqrt{a_r}+\sqrt{a_{r+1}}} = \frac{\sqrt{a_{r+1}}-\sqrt{a_r}}{d}$.
  3. **Sophie Germain / Biquadratic Factorization (`L09 p23–p28`, `L10 p4–p6`):**
     - $r^4 + r^2 + 1 = (r^2 + r + 1)(r^2 - r + 1)$
     - $4r^4 + 1 = (2r^2 + 2r + 1)(2r^2 - 2r + 1)$
     - $r^4 + 2r^2 + 9 = (r^2 + 2r + 3)(r^2 - 2r + 3)$
  4. **Factorial Telescoping (`L10 p11–p18`):** $r \cdot r! = (r+1)! - r!$ and $(r^2+1)r! = [(r+1)^2 - 2r]r! \to$ rewrite as $f(r+1) - f(r)$!
  5. **Trig Telescoping (`L10 p20–p23`):** $\frac{1}{\sin\theta\sin(\theta+d)} = \frac{1}{\sin d}\big[\cot\theta - \cot(\theta+d)\big]$; $\sec r^\circ \sec(r+1)^\circ = \frac{1}{\sin 1^\circ}\big[\tan(r+1)^\circ - \tan r^\circ\big]$.

---

## 5. AM–GM–HM Inequality, Weighted Means & Exp/Log Series

**Sources:** `Sequence and Series 11 - Class Notes.pdf` (`p3–p47`), `Complex Number-I 01 Class Notes.pdf` (`p2`)

- **AM–GM–HM (`a_i > 0` STRICTLY!):**
  $$\frac{a_1+\dots+a_n}{n} \ge (a_1\cdots a_n)^{1/n} \ge \frac{n}{\frac{1}{a_1}+\dots+\frac{1}{a_n}}$$
  **Equality holds iff $a_1 = a_2 = \dots = a_n$!** *(Always check whether all $a_i$ can actually be equal simultaneously!)*
- **Weighted AM–GM Shortcut for Products (`L11 p16, p18`):**
  To maximize $x^p y^q$ given $ax + by = C$ ($x, y > 0$), split into **$p$ copies of $\frac{ax}{p}$** and **$q$ copies of $\frac{by}{q}$**! Maxima occurs when $\frac{ax}{p} = \frac{by}{q}$!
- **Exponential Series ($x \in \mathbb{R}$):**
  $$e^x = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \dots, \qquad e = \sum_{n=0}^{\infty}\frac{1}{n!}, \qquad e^{-1} = \sum_{n=0}^{\infty}\frac{(-1)^n}{n!}$$
- **Logarithmic Series ($-1 < x \le 1$):**
  $$\ln(1+x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \dots, \qquad -\ln(1-x) = x + \frac{x^2}{2} + \frac{x^3}{3} + \dots$$
  *(Special case: $\ln 2 = 1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots$)*
