# Permutations and Combinations — Short Notes

> **Subject:** Mathematics (Class 11 / JEE — Arjuna JEE 2.0 2027, TK Sir)  
> **Primary Source PDFs:**
> - `Mathematics/Permutations and Combinations/Permutations and Combinations 01` through `13` (13 lectures, 432 pages; **note exact filename:** `_Permutations and Combinations 4 _ Class Notes.pdf`)
> - `Mathematics/Permutations and Combinations/Assignment 04  Permutations and Combinations (Diwali Assignment).pdf` (11 pages)

---

## 1. Fundamental Principle of Counting & Restricted Permutations

**Sources:** `PnC 01–03`, `_Permutations and Combinations 4 _ Class Notes.pdf`

- **Multiplication vs Addition:** Sequential "AND" choices $\implies$ multiply; mutually exclusive "OR" cases $\implies$ add.
- **Digits with `0` Trap (`L01 p20`, `L02 p16`, `L03 p17`):** When counting even numbers or numbers divisible by $4, 5, 25$ that include digit `0`, **ALWAYS split into `0` at the units place vs non-zero even digit at the units place!**
- **Core Permutation Theorems (`L02 p24–p25`, `L03 p18`):**
  - $n$ distinct objects, all at a time: $n!$ (no rep) · $n^n$ (with rep).
  - $r$ out of $n$ distinct: ${}^nP_r = \frac{n!}{(n-r)!}$ (no rep) · $n^r$ (with rep).
  - Alike objects ($p$ of A, $q$ of B, $r$ of C): $\dfrac{n!}{p!\,q!\,r!}$.
- **String / Tie Method (`L03 p10, p14`):** Objects that MUST be together $\implies$ tie into 1 bundle; multiply by internal permutations of the bundle.
- **Gap Method (`L03 p14–p16`, `L04 p4–p5`):** Objects where NO TWO may be together $\implies$ arrange the other $m$ objects first ($m!$ ways), creating **$m + 1$ gaps**, then place $k$ restricted objects in ${}^{m+1}C_k \cdot k!$ ways!
- **Fixed Relative Order Trick (`L04 p10–p15`):** To ensure $r$ chosen objects keep a fixed relative order (e.g., vowels alphabetical, heights increasing), **treat those $r$ objects as IDENTICAL** and divide total permutations by **$r!$**!

---

## 2. Dictionary Rank, Divisibility by 11 & Selection of Mixed Objects

**Sources:** `PnC 05–09` (`L05 p7–p19`, `L06 p13–p26`, `L07 p16–p24`, `L08 p15–p20`, `L09 p3–p23`)

- **Dictionary Rank (`L04 p20`, `L05 p7–p11`):**
  1. Sort letters alphabetically (tracking duplicates!).
  2. Fix each position left-to-right; count letters strictly smaller than the target letter remaining, multiply by $\frac{(\text{remaining})!}{\text{duplicates}!}$.
  3. **Add $+1$** at the end for the rank of the target word itself! *(Reverse-rank: peel off biggest factorial blocks until hitting target position!)*
- **Divisibility by 11 (`L05 p15–p19`):** $|S_{\text{odd}} - S_{\text{even}}| = 0, 11, 22, \dots$; combine with $S_{\text{odd}} + S_{\text{even}} = \text{sum of digits}$ to find exact parity-compatible pairs $(S_{\text{odd}}, S_{\text{even}})$!
- **Selection of "At Least One" (`L11 p3–p16`, `L12 p3–p5`):**
  - $n$ **distinct** objects: $2^n - 1$.
  - $n$ **identical** objects: $(n + 1) - 1 = n$.
  - **Mixed** ($p$ identical of A, $q$ identical of B, $r$ distinct): $(p+1)(q+1)\cdot 2^r - 1$.
- **Selection of Non-Consecutive Objects (`L08 p15–p19`):**
  - From $n$ objects **in a line**, pick $r$ with no two adjacent: **${}^{n-r+1}C_r$**.
  - From $n$ objects **on a circle**, pick $r$ with no two adjacent: **${}^{n-r}C_r + {}^{n-r-1}C_{r-1} = \dfrac{n}{n-r}{}^{n-r}C_r$**.
- **Exponent of Prime $p$ in $n!$ (`L09 p18–p21`):** $E_p(n!) = \left[\frac{n}{p}\right] + \left[\frac{n}{p^2}\right] + \left[\frac{n}{p^3}\right] + \dots$. For composite $m = p^a q^b$, take $\min\!\left(\left[\frac{E_p}{a}\right], \left[\frac{E_q}{b}\right]\right)$.
- **Alike Objects Taken Some at a Time (`L09 p3–p13`):** **NEVER** use ${}^nP_r$! Always make cases by **frequency pattern** (e.g., 4 letters: all 4 diff · 2 alike + 2 diff · 2 alike + 2 alike · 3 alike + 1 diff · all 4 alike), select groups via ${}^kC_j$, then permute each case!

---

## 3. Geometrical Selections

**Sources:** `PnC 07–08` (`L07 p16–p23`, `L08 p20`)

- **Triangles from $n$ points ($p_1, p_2, p_3$ collinear on 3 sets):** ${}^nC_3 - \sum {}^pC_3$.
- **Diagonals of $n$-gon:** ${}^nC_2 - n = \dfrac{n(n-3)}{2}$.
- **Triangles sharing sides with convex $n$-gon (`L08 p20`):**
  - Exactly 2 sides common: $n$.
  - Exactly 1 side common: $n(n - 4)$.
  - **No** side common: $\dfrac{n(n-4)(n-5)}{6}$!
- **Max intersections (`L07 p23`):** $l$ lines $\to {}^lC_2$; $c$ circles $\to 2\cdot {}^cC_2$; lines & circles $\to 2lc$ (subtract losses from parallel lines / concentric circles!).

---

## 4. Grouping, Circular Permutation & Distribution

**Sources:** `PnC 10–12` (`L10 p6–p23`, `L11 p20–p25`)

- **Grouping of Distinct Objects (`L10 p6–p9`):**
  - Unequal sizes ($m \ne n \ne p$): $\dfrac{(m+n+p)!}{m!\,n!\,p!}$.
  - Equal group sizes (say $k$ groups of size $m$): divide by **$k!$** if groups are **unlabeled (identical)**; multiply back by $k!$ if **distributed to $k$ distinct persons**!
- **Circular Permutation (`L11 p20–p25`):**
  - $n$ distinct persons around table: $(n - 1)!$.
  - Necklace / garland (CW $\equiv$ ACW): $\dfrac{(n-1)!}{2}$ (for $n \ge 3$).
  - **Trap:** Once **1** person/marker is seated (or chairs are numbered!), remaining $n-1$ seats become **distinct/linear**!

---

## 5. Divisors, Beggar's Method (Stars & Bars) & Derangement

**Sources:** `PnC 12–13` (`L12 p7–p26`, `L13 p3–p26`)

- **Divisors of $N = p_1^{\alpha_1} p_2^{\alpha_2}\cdots p_k^{\alpha_k}$:**
  - Total divisors: $\prod(\alpha_i + 1)$.
  - Sum of divisors: $\prod \frac{p_i^{\alpha_i+1} - 1}{p_i - 1}$.
  - Product of divisors: $N^{(\text{total divisors})/2}$.
  - Ways to write $N$ as product of **2 coprime factors**: $2^{k-1}$ (`L12 p19`).
- **Beggar's Method (Identical Objects $\to$ Distinct Persons, `L12 p22–p26`, `L13 p3–p19`):**
  - Non-negative solutions ($x_i \ge 0$) to $x_1 + \dots + x_r = n$: **${}^{n+r-1}C_{r-1}$**.
  - Positive solutions ($x_i \ge 1$) to $x_1 + \dots + x_r = n$: **${}^{n-1}C_{r-1}$**.
  - General lower bounds ($x_i \ge c_i$): **Pre-give $c_i$**, replace $n' = n - \sum c_i$, then apply non-negative formula!
  - Inequality $x_1 + \dots + x_r \le n$ ($x_i \ge 0$): add **dummy slack variable $x_{r+1} \ge 0$** $\implies {}^{n+r}C_r$!
- **Derangement ($D_n$, `L13 p22–p26`):** Number of permutations where **NO** item occupies its own position:
  $$D_n = n!\left(1 - \frac{1}{1!} + \frac{1}{2!} - \frac{1}{3!} + \dots + \frac{(-1)^n}{n!}\right)$$
  **Memorize:** $D_1 = 0,\; D_2 = 1,\; D_3 = 2,\; D_4 = 9,\; D_5 = 44,\; D_6 = 265$!
