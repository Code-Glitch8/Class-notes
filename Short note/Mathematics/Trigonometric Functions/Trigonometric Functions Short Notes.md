# Trigonometric Functions — Short Notes

> **Subject:** Mathematics (Class 11 / JEE — Arjuna JEE 2.0 2027, TK Sir)  
> **Primary Source PDFs:** `Mathematics/Trigonometric Functions/Trigonometric Functions 01` through `14` (14 lectures, 557 pages)  
> **Note on source filename:** Lecture 05 is stored verbatim with a double extension: `Trigonometric Functions 05 Class Notes.pdf.pdf`.  
> **Cross-chapter spillover:** `Trigonometric Functions 01 Class Notes.pdf` (`p2–p12`) covers **Quadratic Equations — Miscellaneous Case of LOR, Nature of Roots & 2-degree Factorization Condition** (also referenced in `Quadratic Equations`).

---

## 1. Fundamental Identities, Radians & Allied Angles

**Sources:** `Trigonometric Functions 01–03` (`L01 p23–p27`, `L02 p6–p36`, `L03 p8–p22`)

- **Radian–Arc–Sector:** $\pi\text{ rad} = 180^\circ$; arc length $l = r\theta$; sector area $A = \frac{1}{2}r^2\theta = \frac{1}{2}lr$ ($\theta$ strictly in radians!).
- **Negative angles (`L02 p36`):** $\cos(-\theta) = \cos\theta$, $\sec(-\theta) = \sec\theta$; all other four ratios are odd ($-\text{ratio}(\theta)$).
- **Power-Reduction Identities (`L01 p23`, `L02 p6, p12`):**
  - $\sin^4 x + \cos^4 x = 1 - 2\sin^2 x\cos^2 x = 1 - \frac{1}{2}\sin^2 2x$
  - $\sin^6 x + \cos^6 x = 1 - 3\sin^2 x\cos^2 x = 1 - \frac{3}{4}\sin^2 2x$
  - **Shortcut identity:** If $P_n = \cos^n\theta + \sin^n\theta$, then **$2P_6 - 3P_4 = -1$** (independent of $\theta$!).
- **ASTC / Allied Angles (`L03 p8`):**
  1. Treat $\theta$ as acute; determine quadrant of RHS angle and sign of the **original** function.
  2. $n\pi \pm \theta$ ($180^\circ, 360^\circ$): function **unchanged**. $(2n+1)\frac{\pi}{2} \pm \theta$ ($90^\circ, 270^\circ$): co-function swap ($\sin\leftrightarrow\cos,\; \tan\leftrightarrow\cot,\; \sec\leftrightarrow\csc$).
- **Supplementary Pair Shortcut (`L03 p22`):** If $A + B = \pi$, then $\sin A = \sin B$ and $\cos A + \cos B = 0$.

---

## 2. Compound, Multiple, Triple & Sub-Multiple Angles

**Sources:** `Trigonometric Functions 03–07` (`L04 p9–p27`, `L05 p5–p33`, `L06 p4–p23`, `L07 p5–p25`)

- **Compound Angles:**
  - $\sin(A\pm B) = \sin A\cos B \pm \cos A\sin B$
  - $\cos(A\pm B) = \cos A\cos B \mp \sin A\sin B$
  - $\tan(A\pm B) = \dfrac{\tan A \pm \tan B}{1 \mp \tan A\tan B}$
  - **Difference of Squares:** $\sin(A+B)\sin(A-B) = \sin^2 A - \sin^2 B = \cos^2 B - \cos^2 A$; $\cos(A+B)\cos(A-B) = \cos^2 A - \sin^2 B$.
- **Double & Tangent-Half-Angle (`L05 p6`):**
  - $\sin 2\theta = 2\sin\theta\cos\theta = \dfrac{2\tan\theta}{1+\tan^2\theta}$
  - $\cos 2\theta = \cos^2\theta - \sin^2\theta = 2\cos^2\theta - 1 = 1 - 2\sin^2\theta = \dfrac{1-\tan^2\theta}{1+\tan^2\theta}$
  - $\tan 2\theta = \dfrac{2\tan\theta}{1-\tan^2\theta}$ · $1 + \cos 2\theta = 2\cos^2\theta$ · $1 - \cos 2\theta = 2\sin^2\theta$
- **Triple Angles (`L05`, `L06 p4, p9`):**
  - $\sin 3\theta = 3\sin\theta - 4\sin^3\theta = 4\sin\theta\sin(60^\circ-\theta)\sin(60^\circ+\theta)$
  - $\cos 3\theta = 4\cos^3\theta - 3\cos\theta = 4\cos\theta\cos(60^\circ-\theta)\cos(60^\circ+\theta)$
  - $\tan 3\theta = \dfrac{3\tan\theta - \tan^3\theta}{1 - 3\tan^2\theta} = \tan\theta\tan(60^\circ-\theta)\tan(60^\circ+\theta)$

### **SHORT TRICK 1 — $A + B = 45^\circ$ (or $225^\circ$) Product (`L04 p24, p27`)**
- If $A + B = \frac{\pi}{4}$ or $\frac{5\pi}{4}$, then **$(1 + \tan A)(1 + \tan B) = 2$**!
- Similarly if $A - B = \frac{\pi}{4}$, then **$(1 + \tan A)(1 - \tan B) = 2$**; and for $A + B = 30^\circ$, $(\sqrt{3} + \tan A)(\sqrt{3} + \tan B) = 4$ (`L05 p33`).
- **Demo (`L04 p27`):** $\dfrac{(1+\tan 37^\circ)(1+\tan 8^\circ)(1+\tan 15^\circ)(1+\tan 30^\circ)}{(1+\tan 2^\circ)(1+\tan 43^\circ)} = \dfrac{2 \times 2}{2} = \mathbf{2}$!

### **SHORT TRICK 2 — $\tan 3A - \tan 2A - \tan A$ Identity (`L04 p9`)**
- Whenever $x + y = z$, **$\tan z - \tan x - \tan y = \tan x\tan y\tan z$**! Instant evaluation of expressions like $\tan 125^\circ + \tan 100^\circ + \tan 100^\circ\tan 125^\circ$ (Wait: check $125^\circ + 100^\circ = 225^\circ \implies \tan 225^\circ = 1$, so $\tan 125^\circ + \tan 100^\circ = 1 - \tan 125^\circ\tan 100^\circ \implies$ sum $= \mathbf{1}$!).

### **SHORT TRICK 3 — Standard Non-Integer Values (`L06–L08`)**
- $\sin 18^\circ = \cos 72^\circ = \dfrac{\sqrt{5}-1}{4}$ · $\cos 36^\circ = \sin 54^\circ = \dfrac{\sqrt{5}+1}{4}$
- $\sin 15^\circ = \cos 75^\circ = \dfrac{\sqrt{3}-1}{2\sqrt{2}}$ · $\cos 15^\circ = \sin 75^\circ = \dfrac{\sqrt{3}+1}{2\sqrt{2}}$ · $\tan 15^\circ = 2 - \sqrt{3}$ · $\tan 22.5^\circ = \sqrt{2} - 1$
- $\tan 7.5^\circ = \sqrt{6} - \sqrt{3} + \sqrt{2} - 2$ (`L08 p17`)
- **60-degree triplet shortcuts (`L07 p22`, `L10 p11–p12, p20`):**
  - $\sin\theta\sin(60^\circ-\theta)\sin(60^\circ+\theta) = \frac{1}{4}\sin 3\theta$
  - $\cos\theta\cos(60^\circ-\theta)\cos(60^\circ+\theta) = \frac{1}{4}\cos 3\theta$
  - $\tan\theta\tan(60^\circ-\theta)\tan(60^\circ+\theta) = \tan 3\theta$
  - $\tan\theta + \tan(60^\circ+\theta) + \tan(120^\circ+\theta) = 3\tan 3\theta$ (`L10 p20`)

---

## 3. Factorization, De-Factorization & Sign-Aware Roots

**Sources:** `Trigonometric Functions 08–11` (`L08 p16–p30`, `L09 p5–p24`, `L11 p12–p17`)

- **De-factorization (Product $\to$ Sum):**
  - $2\sin A\cos B = \sin(A+B) + \sin(A-B)$ · $2\cos A\sin B = \sin(A+B) - \sin(A-B)$
  - $2\cos A\cos B = \cos(A+B) + \cos(A-B)$ · $2\sin A\sin B = \cos(A-B) - \cos(A+B)$ *(order reversed!)*
- **Factorization ($C\text{–}D$ formulas):**
  - $\sin C + \sin D = 2\sin\frac{C+D}{2}\cos\frac{C-D}{2}$ · $\sin C - \sin D = 2\cos\frac{C+D}{2}\sin\frac{C-D}{2}$
  - $\cos C + \cos D = 2\cos\frac{C+D}{2}\cos\frac{C-D}{2}$ · $\cos C - \cos D = -2\sin\frac{C+D}{2}\sin\frac{C-D}{2} = 2\sin\frac{C+D}{2}\sin\frac{D-C}{2}$
- **Square-Root Half-Angle Sign Trap (`L07 p25`, `L11 p16–p17`):**
  $$\sqrt{1 + \sin x} = \left|\cos\frac{x}{2} + \sin\frac{x}{2}\right|, \qquad \sqrt{1 - \sin x} = \left|\cos\frac{x}{2} - \sin\frac{x}{2}\right|$$
  **ALWAYS** check the quadrant of **$x/2$** before dropping the modulus!
- **Radian Comparison (`L11 p12`):** Since $1\text{ rad}\approx 57.3^\circ$, $2\text{ rad}\approx 114.6^\circ$, $3\text{ rad}\approx 171.9^\circ$:
  - $\sin 3 < \sin 1 < \sin 2$ (since $\pi - 2 \approx 1.14 > 1 > \pi - 3 \approx 0.14$!).
  - $\cos 3 < \cos 2 < \cos 1$ ($\cos$ decreases strictly on $[0, \pi]$!).

---

## 4. Conditional Identities, AP Series & Continued Products

**Sources:** `Trigonometric Functions 11–13` (`L12 p8–p20`, `L13 p6–p27`)

- **If $A + B + C = \pi$ (Triangle Identities):**
  - $\sin 2A + \sin 2B + \sin 2C = 4\sin A\sin B\sin C$
  - $\cos 2A + \cos 2B + \cos 2C = -1 - 4\cos A\cos B\cos C$
  - $\sin A + \sin B + \sin C = 4\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}$
  - $\cos A + \cos B + \cos C = 1 + 4\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}$
  - $\tan A + \tan B + \tan C = \tan A\tan B\tan C$ · $\cot A\cot B + \cot B\cot C + \cot C\cot A = 1$
  - $\tan\frac{A}{2}\tan\frac{B}{2} + \tan\frac{B}{2}\tan\frac{C}{2} + \tan\frac{C}{2}\tan\frac{A}{2} = 1$
  - **Algebraic Substitution Trick (`L12 p14`):** If $x+y+z = xyz$, put $x = \tan A, y = \tan B, z = \tan C$! If $xy+yz+zx = 1$, put $x = \tan\frac{A}{2}$ (or $\cot A$)!
- **Sum of Sines / Cosines of $n$ Angles in AP (first term $\alpha$, common diff $\beta$):**
  $$\sum_{k=0}^{n-1} \sin(\alpha + k\beta) = \frac{\sin\left(\frac{n\beta}{2}\right)}{\sin\left(\frac{\beta}{2}\right)}\sin\!\left(\alpha + \frac{n-1}{2}\beta\right), \qquad \sum_{k=0}^{n-1} \cos(\alpha + k\beta) = \frac{\sin\left(\frac{n\beta}{2}\right)}{\sin\left(\frac{\beta}{2}\right)}\cos\!\left(\alpha + \frac{n-1}{2}\beta\right)$$
  *(Watch out: $\sin(\beta/2) \ne 0$, i.e. $\beta \ne 2m\pi$!)*
- **Cosine Doubling Product (`L13 p25–p27`):**
  $$\cos\theta\cos 2\theta\cos 4\theta\cdots\cos(2^{n-1}\theta) = \frac{\sin(2^n\theta)}{2^n\sin\theta}$$
  *(Multiply and divide by $2\sin\theta$ and telescope using $\sin 2\alpha = 2\sin\alpha\cos\alpha$!)*

---

## 5. Range (Maximum & Minimum Values)

**Source:** `Trigonometric Functions 14 _ Class Notes.pdf` (`p3–p19`)

| Expression Form | Exact Range | Condition / Trap |
|---|---|---|
| $a\sin x + b\cos x + c$ | $\big[c - \sqrt{a^2+b^2},\; c + \sqrt{a^2+b^2}\big]$ | Divide by $\sqrt{a^2+b^2}$; works only when angles match! |
| $\sin^{2k}x + \cos^{2k}x$ | $[2^{1-k},\; 1]$ | e.g., $k=2$: $[1/2, 1]$; $k=3$: $[1/4, 1]$ |
| $a\sin^2 x + b\cos^2 x$ | $[\min(a,b),\; \max(a,b)]$ | Because $\sin^2 x + \cos^2 x = 1$ (convex combination!) |
| $a\tan^2 x + b\cot^2 x$ ($a,b>0$) | $[2\sqrt{ab},\; \infty)$ | AM–GM (equality at $\tan^2 x = \sqrt{b/a}$ is real!) |
| $a\sec^2 x + b\csc^2 x$ ($a,b>0$) | $[(\sqrt{a}+\sqrt{b})^2,\; \infty)$ | Write $a(1+\tan^2)+b(1+\cot^2) = a+b + (a\tan^2+b\cot^2)$! (**TRAP:** NOT $2\sqrt{ab}$!) |
| $\frac{1}{p + q\sin x}$ | Check if $0 \in [p-|q|, p+|q|]$! | If $0$ is inside denominator range, range splits into $(-\infty, \dots]\cup[\dots, \infty)$ (`L14 p8`)! |
