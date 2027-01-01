# Circles — Short Notes

> **Subject:** Mathematics (Class 11 / JEE — Arjuna JEE 2.0 2027, TK Sir)  
> **Primary Source PDFs:** `Mathematics/Circles/Circles 1 Class Notes.pdf` (41p), `Circles 2 _ Class Notes.pdf` (37p), `Circles 3 _ Class Notes.pdf` (40p) — **3 lectures, 118 pages total**  
> **Coverage note (honest shortage disclosure):** Only Lectures 01–03 of Circles are present in this repository (covering Homogenization, Standard/General/Diametric Forms, Intercepts, and Position of a Point w.r.t. a Circle). Advanced circle topics (tangents, chord of contact, pair of tangents, orthogonality, radical axis, family of circles) are **not** yet present in the source PDFs.

---

## 1. Homogenization (Cross-Link with Straight Lines)

**Source:** `Circles 1 Class Notes.pdf` (`p3–p12`)

- To obtain the joint equation of the two rays from **origin $(0, 0)$** to the intersection points of $x^2 + y^2 = r^2$ (or any 2nd-degree curve) with line $lx + my = n$:
  $$x^2 + y^2 - r^2\left(\frac{lx + my}{n}\right)^2 = 0$$
- The chord subtends **$90^\circ$ at origin** iff **coeff$(x^2) + $ coeff$(y^2) = 0$** (`L01 p12`).

---

## 2. Equations of a Circle (Centre–Radius, General, Diametric)

**Sources:** `Circles 1 Class Notes.pdf` (`p25–p31`), `Circles 2 _ Class Notes.pdf` (`p7–p27`)

- **Centre–Radius Form:** $(x - h)^2 + (y - k)^2 = r^2$.
- **General Form:** $x^2 + y^2 + 2gx + 2fy + c = 0$
  - Centre: **$(-g, -f)$** *(half the coeff with opposite sign!)*.
  - Radius: **$r = \sqrt{g^2 + f^2 - c}$**.
  - **Conditions for a general 2nd-degree equation to be a circle:** $\text{coeff}(x^2) = \text{coeff}(y^2) \ne 0$, **$\text{coeff}(xy) = 0$**, and $g^2 + f^2 - c > 0$ (real circle) / $= 0$ (point circle) / $< 0$ (imaginary circle).
- **Diametric Form (`L02 p18–p20`):** Circle with endpoints of diameter $(x_1, y_1)$ and $(x_2, y_2)$:
  $$(x - x_1)(x - x_2) + (y - y_1)(y - y_2) = 0$$
  - **Cyclic / Tangents Shortcut (`L02 p18`):** If $OP$ and $OQ$ are tangents from $O$ to a circle with centre $C$, then $\angle OPC = \angle OQC = 90^\circ \implies$ **$OC$ is the diameter of the circumcircle of $\triangle OPQ$!**
- **Mirror Image of a Circle (`L02 p9, p11`):** Reflect **only the centre** in the mirror line; the **radius $r$ stays identical**! *(Watch for scaled equation $5x^2 + 5y^2 + \dots$ — divide by $5$ FIRST before reading $g, f, c$!)*
- **Constrained Optimization on a Circle (`L02 p27`):** For point $P$ on circle (centre $C$, radius $r$) and external/fixed point $A$:
  - $\text{Min } PA = |AC - r|$ · $\text{Max } PA = AC + r$.
  - Max/min of linear $ax + by$ on $(x-h)^2 + (y-k)^2 = r^2$: put $x = h + r\cos\theta, y = k + r\sin\theta \implies \mathbf{ah + bk \pm r\sqrt{a^2 + b^2}}$!

---

## 3. Intercepts on Coordinate Axes & Special Touching Circles

**Source:** `Circles 3 _ Class Notes.pdf` (`p4–p21`)

For $x^2 + y^2 + 2gx + 2fy + c = 0$:

| Geometric Property | Exact Formula / Condition | Note / Trap |
|---|---|---|
| **$x$-axis intercept** | $2\sqrt{g^2 - c}$ | Real cuts iff $g^2 > c$; **touches $x$-axis** iff **$g^2 = c$**; misses iff $g^2 < c$ |
| **$y$-axis intercept** | $2\sqrt{f^2 - c}$ | Real cuts iff $f^2 > c$; **touches $y$-axis** iff **$f^2 = c$**; misses iff $f^2 < c$ |
| **Passes through origin** | **$c = 0$** | Intercepts are $2|g|$ and $2|f|$ (`L03 p4, p20`) |
| **Touches both axes** (radius $r$, Q-I) | $(x-r)^2 + (y-r)^2 = r^2$ | Check **sign of centre** in Q-II/III/IV! Two solutions through an interior point (`L03 p8–p9`) |
| **Touches $x$-axis at $(a, 0)$** | Centre $(a, \pm r)$, radius $r$ | **Sign trap:** If circle lies *below* $x$-axis, centre is $(a, -r)$ so $y$-coeff is **$+2ry$** (`L03 p19`)! |
| **Chord of length $L$ on line $l$** | $L = 2\sqrt{r^2 - d^2}$ | $d =$ perpendicular distance from centre to line $l$ (`L03 p21, p32`) |

### **Exact 3 Common Points with Coordinate Axes (`L03 p18`, JEE Adv 2017)**
A circle intersects the $x$- and $y$-axes in **exactly 3 distinct points** in ONE of three ways:
1. Touches $x$-axis ($g^2 = c$) and cuts $y$-axis twice ($f^2 > c$) — **check $c \ne 0$!**
2. Touches $y$-axis ($f^2 = c$) and cuts $x$-axis twice ($g^2 > c$) — **check $c \ne 0$!**
3. **Passes through $(0, 0)$** ($c = 0$) and cuts both axes at two other non-zero points ($g \ne 0, f \ne 0$)! *(Almost everyone forgets Case 3!)*

---

## 4. Position of a Point w.r.t. a Circle ($S_1$)

**Source:** `Circles 3 _ Class Notes.pdf` (`p28`)

Let $S \equiv x^2 + y^2 + 2gx + 2fy + c = 0$ (leading coeff **$+1$**!) and $S_1 = x_1^2 + y_1^2 + 2gx_1 + 2fy_1 + c$:
- $S_1 < 0$: **Inside** (0 real tangents can be drawn!).
- $S_1 = 0$: **On the circle** (1 tangent).
- $S_1 > 0$: **Outside** (2 real tangents; length of tangent $= \sqrt{S_1}$!).
