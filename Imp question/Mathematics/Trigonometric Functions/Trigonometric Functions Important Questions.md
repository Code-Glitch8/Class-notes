# Trigonometric Functions — Important Questions

> **Subject:** Mathematics (Class 11 / JEE — TK Sir)  
> **Primary Sources:** `Mathematics/Trigonometric Functions/Trigonometric Functions 01–14` (Note: Lecture 05 filename ends in `.pdf.pdf`.)

---

## A. Important Concepts & Formulas Recap
- $2P_6 - 3P_4 = -1$ where $P_n = \sin^n x + \cos^n x$.
- $(1+\tan A)(1+\tan B) = 2$ for $A+B = \frac{\pi}{4}$ or $\frac{5\pi}{4}$; $\tan z - \tan x - \tan y = \tan x\tan y\tan z$ for $x+y=z$.
- $60^\circ$ triplets: $\sin\theta\sin(60^\circ-\theta)\sin(60^\circ+\theta) = \frac{1}{4}\sin 3\theta$; $\tan$ product $= \tan 3\theta$.
- Cosine doubling product: $\prod_{k=0}^{n-1}\cos(2^k\theta) = \frac{\sin(2^n\theta)}{2^n\sin\theta}$.
- $\sqrt{1\pm\sin x} = |\cos\frac{x}{2}\pm\sin\frac{x}{2}|$ — **check quadrant of $x/2$!**
- Range of $a\cos x + b\sin x = [-\sqrt{a^2+b^2}, \sqrt{a^2+b^2}]$; range of $a\sec^2 x + b\csc^2 x = [(\sqrt{a}+\sqrt{b})^2, \infty)$.

---

## B. Important Questions (Diverse Concepts & Tricks)

1. **Q1 — Power-Reduction Elimination**  
   **Topic:** Fundamental Identities  
   **Source PDF:** `Mathematics/Trigonometric Functions/Trigonometric Functions 01 Class Notes.pdf`  
   **Source page:** `Page 26–27` *(also `L02 p8`)* — *JEE Main 2021*  
   **Concept:** Converting $15\sin^4\alpha + 10\cos^4\alpha = 6$ into a perfect square via $\frac{15}{6}\sin^4\alpha + \frac{10}{6}\cos^4\alpha = (\sin^2\alpha+\cos^2\alpha)^2$.  
   **Question:** If $15\sin^4\alpha + 10\cos^4\alpha = 6$ for some $\alpha \in \mathbb{R}$, find $27\sec^6\alpha + 8\csc^6\alpha$.  
   **Answer:** **250** (Option D)  
   **Solution:** Divide by $6$: $\frac{5}{2}\sin^4\alpha + \frac{5}{3}\cos^4\alpha = (\sin^2\alpha+\cos^2\alpha)^2 \implies \frac{3}{2}\sin^4\alpha - 2\sin^2\alpha\cos^2\alpha + \frac{2}{3}\cos^4\alpha = 0 \implies \left(\sqrt{\frac{3}{2}}\sin^2\alpha - \sqrt{\frac{2}{3}}\cos^2\alpha\right)^2 = 0$. Hence $\tan^2\alpha = \frac{2}{3} \implies \sec^2\alpha = \frac{5}{3},\; \csc^2\alpha = \frac{5}{2}$. Thus $27\left(\frac{125}{27}\right) + 8\left(\frac{125}{8}\right) = 125 + 125 = \mathbf{250}$.

2. **Q2 — Compound Angle with Quadrant Tracking**  
   **Topic:** Compound & Double Angles  
   **Source PDF:** `Mathematics/Trigonometric Functions/Trigonometric Functions 06 Class Notes.pdf`  
   **Source page:** `Page 5` — *JEE Main 2026*  
   **Concept:** Writing $2\alpha = (\alpha+\beta) + (\alpha-\beta)$ and rigorously bounding the quadrants of $P=\alpha+\beta$ and $Q=\alpha-\beta$.  
   **Question:** Let $\cos(\alpha+\beta) = -\frac{1}{10}$ and $\sin(\alpha-\beta) = \frac{3}{8}$, where $0 < \alpha < \frac{\pi}{3}$ and $0 < \beta < \frac{\pi}{4}$. If $\tan 2\alpha = \frac{3(1-r\sqrt{5})}{\sqrt{11}(s+\sqrt{5})}$ ($r, s \in \mathbb{N}$), find $r + s$.  
   **Answer:** **20**  
   **Solution:** $0 < P = \alpha+\beta < 105^\circ$ and $\cos P < 0 \implies P \in \text{II quad} \implies \tan P = -3\sqrt{11}$. Also $-45^\circ < Q = \alpha-\beta < 60^\circ$ and $\sin Q > 0 \implies Q \in \text{I quad} \implies \tan Q = \frac{3}{\sqrt{55}}$. Thus:
   $$\tan 2\alpha = \tan(P+Q) = \frac{-3\sqrt{11} + 3/\sqrt{55}}{1 + 9\sqrt{11}/\sqrt{55}} = \frac{3(1 - 11\sqrt{5})/\sqrt{55}}{1 + 9/\sqrt{5}} = \frac{3(1-11\sqrt{5})}{\sqrt{11}(9+\sqrt{5})}$$
   Hence $r = 11,\; s = 9 \implies r + s = \mathbf{20}$.

3. **Q3 — Quadratic Roots & Half-Angle Sign Check**  
   **Topic:** Compound Angles + Quadratic + Half-Angle  
   **Source PDF:** `Mathematics/Trigonometric Functions/Trigonometric Functions 07 _ Class Notes.pdf`  
   **Source page:** `Page 9` *(also `L06 p29`)* — *JEE Main 2026 April*  
   **Concept:** Connecting Vieta's formulas to $\tan(A+B)$ and determining the sign of $\cos(A+B)$!  
   **Question:** Let $\tan A, \tan B$ with $A, B \in (-\pi/2, \pi/2)$ be roots of $x^2 - 2x - 5 = 0$. Find $20\sin^2\!\left(\frac{A+B}{2}\right)$.  
   **Answer:** **$10 - 3\sqrt{10}$** (Option C)  
   **Solution:** $\tan A + \tan B = 2$, $\tan A\tan B = -5 \implies \tan(A+B) = \frac{2}{1-(-5)} = \frac{1}{3}$. Since $\tan A$ and $\tan B$ have **opposite signs**, one angle is in $(0,\pi/2)$ and the other in $(-\pi/2, 0)$, so $A+B \in (-\pi/2, \pi/2) \implies \cos(A+B) = +\frac{3}{\sqrt{10}} > 0$! Therefore $20\sin^2\!\left(\frac{A+B}{2}\right) = 10\big(1 - \cos(A+B)\big) = \mathbf{10 - 3\sqrt{10}}$.

4. **Q4 — Half-Angle Square-Root Collapse**  
   **Topic:** Compound & Double Angles + Quadrant Sign  
   **Source PDF:** `Mathematics/Trigonometric Functions/Trigonometric Functions 11 Class Notes.pdf`  
   **Source page:** `Page 29` — *JEE Mains 2026 (24 Jan, Shift-1)*  
   **Concept:** Recognizing $\sin(7x - 13x/2) + \cos(7x - 13x/2)$ and picking the right sign when taking square root!  
   **Question:** If $\cot x = \frac{5}{12}$ for $x \in (\pi, 3\pi/2)$, evaluate $\sin 7x\left(\cos\frac{13x}{2} + \sin\frac{13x}{2}\right) + \cos 7x\left(\cos\frac{13x}{2} - \sin\frac{13x}{2}\right)$.  
   **Answer:** **$\frac{1}{\sqrt{13}}$** (Option D)  
   **Solution:** Group by $\sin(A-B)$ and $\cos(A-B)$: expression $= \sin(7x - \frac{13x}{2}) + \cos(7x - \frac{13x}{2}) = \sin\frac{x}{2} + \cos\frac{x}{2} = \alpha$. Here $\alpha^2 = 1 + \sin x = 1 - \frac{12}{13} = \frac{1}{13}$. Since $x \in (\pi, 3\pi/2)$, $\frac{x}{2} \in (\pi/2, 3\pi/4)$ where $\sin\frac{x}{2} > |\cos\frac{x}{2}|$, so $\alpha > 0 \implies \alpha = \mathbf{+\frac{1}{\sqrt{13}}}$.

5. **Q5 — Symmetry Pairing in Weighted Sine Series**  
   **Topic:** AP Series + Allied Angles  
   **Source PDF:** `Mathematics/Trigonometric Functions/Trigonometric Functions 13 Class Notes.pdf`  
   **Source page:** `Page 18`  
   **Concept:** Pairing $k\sin k^\circ$ with $(180-k)\sin(180-k)^\circ = (180-k)\sin k^\circ$!  
   **Question:** Find the arithmetic mean of $2\sin 2^\circ,\; 4\sin 4^\circ,\; 6\sin 6^\circ, \dots$ up to 90 terms (multiple-correct).  
   **Answer:** **$\cot 1^\circ$** and **$\frac{\cos^2 20^\circ - \sin^2 19^\circ}{\sin^2 26^\circ - \sin^2 25^\circ}$** (Options A, C)  
   **Solution:** $\text{AM} = \frac{180(\sin 2^\circ+\sin 4^\circ+\dots+\sin 88^\circ) + 90\sin 90^\circ + 0}{90} = 2\cdot\frac{\sin 44^\circ}{\sin 1^\circ}\sin 45^\circ + 1 = \frac{\sqrt{2}\sin 44^\circ + \sin 1^\circ}{\sin 1^\circ} = \frac{\cos 1^\circ - \sin 1^\circ + \sin 1^\circ}{\sin 1^\circ} = \mathbf{\cot 1^\circ}$ (since $\sqrt{2}\sin 44^\circ = \sqrt{2}\sin(45^\circ - 1^\circ) = \cos 1^\circ - \sin 1^\circ$). Option C simplifies to $\frac{\cos 39^\circ \cos 1^\circ}{\sin 51^\circ \sin 1^\circ} = \cot 1^\circ$!

6. **Q6 — Telescoping Cosine Doubling Product**  
   **Topic:** Continued Products  
   **Source PDF:** `Mathematics/Trigonometric Functions/Trigonometric Functions 13 Class Notes.pdf`  
   **Source page:** `Page 27`  
   **Concept:** Successively applying $2\sin\alpha\cos\alpha = \sin 2\alpha$ over 2008 doublings!  
   **Question:** Evaluate $\sin\!\left(\frac{\pi}{2^{2009}}\right)\cos\!\left(\frac{\pi}{2^{2009}}\right)\cos\!\left(\frac{\pi}{2^{2008}}\right)\cdots\cos\!\left(\frac{\pi}{2^3}\right)\cos\!\left(\frac{\pi}{2^2}\right)$.  
   **Answer:** **$\frac{1}{2^{2008}}$** (Option B)  
   **Solution:** There are $2009 - 2 + 1 = 2008$ cosine factors. Each pairing with $2$ doubles the angle, turning $\sin(\pi/2^{2009})\cos(\pi/2^{2009})\cdots\cos(\pi/2^2)$ into $\frac{1}{2^{2008}}\sin\!\left(2^{2008}\cdot\frac{\pi}{2^{2009}}\right) = \frac{\sin(\pi/2)}{2^{2008}} = \mathbf{\frac{1}{2^{2008}}}$.

7. **Q7 — Combined $a\cos\theta + b\sin\theta$ Maximum (Phase-Shifted Term)**  
   **Topic:** Maximum & Minimum Values  
   **Source PDF:** `Mathematics/Trigonometric Functions/Trigonometric Functions 14 _ Class Notes.pdf`  
   **Source page:** `Page 19` — *JEE Main 2019 (Jan Shift-I)*  
   **Concept:** Expanding $\sin(\theta - \pi/6)$ **before** applying $\sqrt{A^2 + B^2}$!  
   **Question:** Find the maximum value of $3\cos\theta + 5\sin\!\left(\theta - \frac{\pi}{6}\right)$ for real $\theta$.  
   **Answer:** **$\sqrt{19}$** (Option D)  
   **Solution:** $3\cos\theta + 5\left(\frac{\sqrt{3}}{2}\sin\theta - \frac{1}{2}\cos\theta\right) = \frac{1}{2}\cos\theta + \frac{5\sqrt{3}}{2}\sin\theta$. Max $= \sqrt{\frac{1}{4} + \frac{75}{4}} = \sqrt{\frac{76}{4}} = \mathbf{\sqrt{19}}$.

---

## C. Student-Trap Questions

| # | Topic | Source PDF & Page | Main Concept | Tricky Point & Common Wrong Approach | Correct Solution & Answer |
|---|---|---|---|---|---|
| T1 | $\sqrt{1\pm\sin x}$ Sign | `Trigonometric Functions 11 Class Notes.pdf`, `p16–p17` | Quadrant of $A/2 = 170^\circ$ | Dropping modulus blindly to claim $2\sin(A/2) = \sqrt{1+\sin A} - \sqrt{1-\sin A}$. | At $A/2 = 170^\circ$, $\sin 170^\circ > 0$ and $\cos 170^\circ < 0$ with $|\cos 170^\circ| > \sin 170^\circ$. So $\sqrt{1+\sin A} = \sin 170^\circ - \cos 170^\circ$ and $\sqrt{1-\sin A} = -\cos 170^\circ - \sin 170^\circ$! Wait: check signs: $\cos 170^\circ + \sin 170^\circ < 0 \implies \sqrt{1+\sin A} = -\cos 170^\circ - \sin 170^\circ$; $\cos 170^\circ - \sin 170^\circ < 0 \implies \sqrt{1-\sin A} = -\cos 170^\circ + \sin 170^\circ$. Subtracting: $\sqrt{1-\sin A} - \sqrt{1+\sin A} = 2\sin 170^\circ$ (**Ans D**: $-\sqrt{1+\sin A} + \sqrt{1-\sin A}$!). |
| T2 | Reciprocal Range Splitting | `Trigonometric Functions 14 _ Class Notes.pdf`, `p8` | Range of $\frac{1}{5 - 7\sin x}$ | Taking reciprocals of endpoints $-2$ and $12$ to write $[-1/2, 1/12]$! | $0$ lies INSIDE $[-2, 12]$! Split around $0$: $(-\infty, -1/2] \cup [1/12, \infty)$. |
| T3 | $\tan A\tan B = -5$ Sign Trap | `Trigonometric Functions 07 _ Class Notes.pdf`, `p9` | $\cos(A+B)$ from $\tan(A+B)=1/3$ | Choosing $\pm 3/\sqrt{10}$ or jumping to $10 + 3\sqrt{10}$ by putting $A+B$ in III quadrant. | Opposite-sign tangents in $(-\pi/2, \pi/2)$ force $A+B \in (-\pi/2, \pi/2)$, so $\cos(A+B) > 0 \implies \mathbf{10 - 3\sqrt{10}}$! |
| T4 | Radian Ordering | `Trigonometric Functions 11 Class Notes.pdf`, `p12` | $\sin 1, \sin 2, \sin 3$ | Treating $1, 2, 3$ as degrees and writing $\sin 1 < \sin 2 < \sin 3$. | They are **radians** ($57.3^\circ, 114.6^\circ, 171.9^\circ$): $\mathbf{\sin 3 < \sin 1 < \sin 2}$! |
| T5 | $\cos^2 10^\circ - \cos 10^\circ\cos 50^\circ + \cos^2 50^\circ$ | `Trigonometric Functions 09 _ Class Notes.pdf`, `p14–p15` (JEE Main 2019) | Symmetric $\theta, 60^\circ-\theta$ value | Expanding numerically or getting stuck with $\cos 20^\circ$ terms. | Constant identity $\cos^2\theta - \cos\theta\cos(60^\circ-\theta) + \cos^2(60^\circ-\theta) = \mathbf{\frac{3}{4}}$ (Opt C)! |
| T6 | AM of $180\sin 180^\circ$ | `Trigonometric Functions 13 Class Notes.pdf`, `p18` | Last term $= 0$ | Counting 89 terms instead of 90 when dividing for AM (forgetting the $0$ term counts!). | Divide by **90**, not 89 $\implies \mathbf{\cot 1^\circ}$ (Opts A, C)! |

---

## D. Answer Key Summary
`Q1: 250` · `Q2: 20` · `Q3: 10 - 3√10` · `Q4: 1/√13` · `Q5: A, C` · `Q6: 1/2^2008` · `Q7: √19` · `T1: D` · `T2: (-∞, -1/2] ∪ [1/12, ∞)` · `T3: 10 - 3√10` · `T4: sin 3 < sin 1 < sin 2` · `T5: 3/4` · `T6: A, C`.
