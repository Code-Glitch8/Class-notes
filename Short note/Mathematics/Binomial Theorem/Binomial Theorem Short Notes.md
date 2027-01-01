# Binomial Theorem — Short Notes

> **Subject:** Mathematics (Class 11 / JEE — Arjuna JEE 2.0 2027, TK Sir)  
> **Primary Source PDFs:** `Mathematics/Binomial Theorem/Binomial theorem 1` through `8` (8 lectures, 353 pages)

---

## 1. General Term, Constant Term & Middle Term

**Sources:** `Binomial theorem 1–2` (`L01 p6–p25`, `L02 p3–p27`)

- For $n \in \mathbb{N}$: $(x + y)^n = \sum_{r=0}^{n} \binom{n}{r} x^{n-r} y^r$ (**$n + 1$ terms**, homogeneous of degree $n$).
- **General term:** $T_{r+1} = \binom{n}{r} x^{n-r} y^r$ *(index is $r$, term number is **$r + 1$**!)*.
- **$(r+1)\text{-th}$ term from the END** in $(x+y)^n =$ **$(r+1)\text{-th}$ term from the BEGINNING** in $(y+x)^n$ (i.e. $T_{n-r+1}$).
- **Middle term(s):**
  - $n$ even: **1** middle term $\implies T_{\frac{n}{2}+1}$.
  - $n$ odd: **2** middle terms $\implies T_{\frac{n+1}{2}}$ and $T_{\frac{n+3}{2}}$.
- **Ratio of consecutive binomial coefficients (`L02 p24–p26`):** $\dfrac{\binom{n}{r}}{\binom{n}{r-1}} = \dfrac{n - r + 1}{r}$.
- **Number of Rational / Integral Terms (`L03 p9`):** In $(a^{1/p} + b^{1/q})^n$ (with $a, b$ distinct primes/square-free), count $0 \le r \le n$ such that **$p \mid (n-r)$ AND $q \mid r$** (steps of $\operatorname{LCM}(p, q)$!).

---

## 2. Numerically Greatest Term (NGT)

**Source:** `Binomial theorem 3 _ Class Notes.pdf` (`p11–p21`)

In $(x + y)^n$, find the largest $|T_r|$ by setting $\left|\dfrac{T_{r+1}}{T_r}\right| \ge 1$:
$$m = \frac{(n + 1)|y|}{|x| + |y|} = \frac{n + 1}{1 + \left|\frac{x}{y}\right|}$$
- **If $m \notin \mathbb{Z}$:** Unique greatest term is **$T_{[m] + 1}$**.
- **If $m \in \mathbb{Z}$:** **TWO** terms tie for greatest: **$T_m$ AND $T_{m+1}$**! *(Classic exam trap — `L03 p19`!)*

---

## 3. Remainders, Divisibility & Last Two Digits

**Sources:** `Binomial theorem 3 _ Class Notes.pdf` (`p29–p37`), `Binomial theorem 7 _ Class Notes.pdf` (`p29`)

1. Rewrite the base as $k \cdot (\text{divisor}) \pm 1$ (e.g., $64 = 63 + 1$ for mod $9$, or $7^2 = 49 = 50 - 1$ for mod $25$!).
2. Expand using binomial theorem — every term except the last (or last two!) is divisible by the divisor.
3. **Negative Remainder Trap (`L03 p30`):** A remainder mod $d$ MUST lie in $\{0, 1, \dots, d-1\}$! If expansion yields $-r$, add $d$ ($d - r$) — and fractional part $\{x/d\} = \text{rem}/d \in [0, 1)$!
4. **Last Two Digits (`L07 p29`):** Compute mod $100$ by rewriting base so its units digit is $1$ (e.g., $3^{40} = (81)^{10} = (1 + 80)^{10} \equiv 1 + 10(80) \equiv \mathbf{01} \pmod{100}$!).

---

## 4. Integral & Fractional Part Problems ($I + f$ and $f'$)

**Source:** `Binomial theorem 4 Class Notes.pdf` (`p8–p17`), `Binomial theorem 5 Class Notes.pdf` (`p36–p38`)

For $R = (a + b\sqrt{c})^n = I + f$ ($I \in \mathbb{Z},\; 0 \le f < 1$):
1. Choose conjugate $f' = (a - b\sqrt{c})^n$ (or $(b\sqrt{c} - a)^n$!) **strictly inside $(0, 1)$**!
2. Decide whether to **ADD** ($I + f + f'$) or **SUBTRACT** ($I + f - f'$) so that **all irrational $\sqrt{c}$ terms cancel out**!

| Operation | When Used | Value of $f \pm f'$ | Parity of $I$ |
|---|---|---|---|
| **Add:** $I + f + f' = \text{EVEN}$ | Conjugate $(a - b\sqrt{c})^n \in (0, 1)$ has opposite signs on odd $\sqrt{c}$ powers | $0 < f + f' < 2 \implies \mathbf{f + f' = 1}$! | **$I = \text{EVEN} - 1 = \mathbf{ODD}$** |
| **Subtract:** $I + f - f' = \text{EVEN}$ | Leading term $(b\sqrt{c})^n$ is irrational ($n$ odd!) | $-1 < f - f' < 1 \implies \mathbf{f - f' = 0}$ (i.e. $f = f'$)! | **$I = \mathbf{EVEN}$** |

*(Also remember: $R \cdot f' = (a^2 - b^2 c)^n$ — instant identity for $x\{x\}$ or $f^2 + kf$ questions, `L04 p8, p17`!)*

---

## 5. Binomial Coefficients & Series (Types 1–4 + Hockey Stick)

**Sources:** `Binomial theorem 4–7` (`L04 p24–p30`, `L05 p7–p35`, `L06 p3–p44`, `L07 p3–p24`)

### Core Identities
- $\sum_{r=0}^n C_r = 2^n$ · $\sum_{\text{even}} C_r = \sum_{\text{odd}} C_r = 2^{n-1}$ · $\sum_{r=0}^n (-1)^r C_r = 0$.
- **Sum of coefficients in ANY polynomial $P(x, y, z)$:** put $x = y = z = 1$ (`L04 p27, p30`).
- **Hockey-Stick Identity (`L07 p15–p21`):** $\sum_{k=r}^{n} \binom{k}{r} = \binom{n+1}{r+1}$ (also converts geometric series $\sum_{k=0}^{m} x^k(1+x)^{n-k}$!).

### The 4 Types of Binomial Series (`L05 p7`, `L06 p3`)

| Type | Pattern | Fast Solving Trick |
|---|---|---|
| **Type 1** (AP weights) | $\sum r\, C_r = n 2^{n-1}$, $\sum r^2 C_r = \mathbf{n(n+1)2^{n-2}}$ | Pull out $r C_r = n \binom{n-1}{r-1}$ (OR differentiate $(1+x)^n$ and put $x=1$!) |
| **Type 2** (HP weights) | $\sum \dfrac{C_r}{r+1} = \dfrac{2^{n+1}-1}{n+1}$ | Absorb $\frac{C_r}{r+1} = \frac{1}{n+1}\binom{n+1}{r+1}$ (OR integrate $(1+x)^n$ from $0$ to $1$!) |
| **Type 3(B)** (Constant lower-suffix sum) | $\sum_{r=0}^k \binom{m}{r}\binom{n}{k-r} = \mathbf{\binom{m+n}{k}}$ | **Vandermonde / Pocket Trick (`L06 p25–p27`):** Select $k$ people from $m$ boys + $n$ girls! |
| **Type 3(A)** (Constant diff) | $\sum \binom{n}{r}\binom{n}{r+d} = \binom{2n}{n-d}$ | Replace $\binom{n}{r}$ with $\binom{n}{n-r}$ to turn into constant-sum Type 3(B)! |
| **Type 4** (Periodic skipping) | $a_0 + a_3 + a_6 + \dots$ in $(1+x+x^2)^n$ | Substitute **roots of unity** ($x = 1, \omega, \omega^2$, or $1, -1, i, -i$) and average (`L08 p18, p33`)! |

---

## 6. Trinomial & Multinomial Theorem

**Source:** `Binomial theorem 8 Class Notes.pdf` (`p5–p34`)

$$(x_1 + x_2 + \dots + x_k)^n = \sum_{\alpha_1+\dots+\alpha_k = n,\; \alpha_i \ge 0} \frac{n!}{\alpha_1!\alpha_2!\cdots\alpha_k!}\, x_1^{\alpha_1} x_2^{\alpha_2}\cdots x_k^{\alpha_k}$$
- **Total number of distinct terms** (with independent variables): $\binom{n + k - 1}{k - 1}$ *(Beggar's method!)*.
- **For rational terms in $(a^{1/p} + b^{1/q} + c^{1/r})^n$:** enforce $\alpha_1 + \alpha_2 + \alpha_3 = n$ with $p \mid \alpha_1,\; q \mid \alpha_2,\; r \mid \alpha_3$ and sum all valid triples (`L08 p19, p21`)!
