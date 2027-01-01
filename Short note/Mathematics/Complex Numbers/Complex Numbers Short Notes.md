# Complex Numbers — Short Notes

> **Subject:** Mathematics (Class 11 / JEE — Arjuna JEE 2.0 2027, TK Sir)  
> **Primary Source PDFs:** `Mathematics/Complex Numbers/Complex Number-I 01` through `06` (6 lectures, 229 pages)  
> **Cross-chapter spillover:** `Complex Number-I 01 Class Notes.pdf` (`p2–p9, p36–p39`) opens with **Logarithmic / Exponential Series & AM–GM revision** (also referenced in `Sequence and Series`).

---

## 1. Powers of $i$, Algebra & Purely Real / Imaginary Conditions

**Sources:** `Complex Number-I 01–02` (`L01 p19–p34`, `L02 p5–p25`)

- $i^4 = 1$; sum of ANY **4 consecutive powers** of $i$ is **$0$**: $i^k + i^{k+1} + i^{k+2} + i^{k+3} = 0$.
- **Inequality Trap:** Complex numbers are **NOT ordered**! Writing $z_1 > z_2$ is meaningless unless both are purely real.
- **Shortcut — Square Root of $a + ib$ (`L02 p13–p14`):**
  $$\sqrt{a + ib} = \pm\left(\sqrt{\frac{|z| + a}{2}} + i\cdot\operatorname{sgn}(b)\sqrt{\frac{|z| - a}{2}}\right)$$
  *(Fastest trick: write $b = 2xy$ and guess integer/radical $(x, y)$ with $x^2 - y^2 = a$! E.g. $\sqrt{3 - 4i}$: $2xy = -4 \implies (2, -1) \implies x^2-y^2 = 3 \implies \pm(2-i)$!)*
- **Conjugate Condition Shortcut (`L02 p25` — TK Sir M-2!):**
  - $z$ is **purely real** $\iff \mathbf{z = \bar{z}}$
  - $z$ is **purely imaginary** $\iff \mathbf{z + \bar{z} = 0}$ *(check $z \ne 0$ separately if $0$ is excluded!)*
  *(Faster than rationalizing denominators when $z = \frac{f(\theta)}{g(\theta)}$!)*

---

## 2. Conjugate, Modulus & Properties

**Sources:** `Complex Number-I 02–03` (`L02 p16–p34`, `L03 p5–p36`)

- **Core identity (MOST useful in JEE!):** $\mathbf{|z|^2 = z\bar{z}}$!
  - Whenever **$|z| = 1$**, immediately substitute **$\bar{z} = \dfrac{1}{z}$** (`L04 p9`)!
- **Modulus rules:** $|z_1 z_2| = |z_1||z_2|$, $|z^n| = |z|^n$, $|z_1 + z_2|^2 = |z_1|^2 + |z_2|^2 + 2\operatorname{Re}(z_1\bar{z}_2)$.
- **Triangle Inequalities:**
  $$\big||z_1| - |z_2|\big| \le |z_1 \pm z_2| \le |z_1| + |z_2|$$
- **Conjugate rules:** $\overline{z_1 \pm z_2} = \bar{z}_1 \pm \bar{z}_2$, $\overline{z_1 z_2} = \bar{z}_1 \bar{z}_2$, $\overline{z^n} = (\bar{z})^n$.
- **Real Polynomial Trick:** If $z$ is a root of $P(z) = 0$ with real coeffs, $\bar{z}$ is also a root (`L01 p34`, `L03 p10`).

---

## 3. Argument, Polar Form & Euler's Form

**Sources:** `Complex Number-I 03–05` (`L03 p37`, `L04 p8–p27`, `L05 p4–p15`)

- **Principal Argument:** $\operatorname{Arg}(z) \in (-\pi, \pi]$ — **ALWAYS check quadrant of $(x, y)$** before using $\tan^{-1}(y/x)$!
  - Q-I: $\alpha$ · Q-II: $\pi - \alpha$ · Q-III: $-(\pi - \alpha)$ · Q-IV: $-\alpha$, where $\alpha = \tan^{-1}|y/x|$.
- **Argument Properties (like $\log$, modulo $2\pi$!):**
  - $\arg(z_1 z_2) = \arg z_1 + \arg z_2 + 2k\pi$ · $\arg(z_1/z_2) = \arg z_1 - \arg z_2 + 2k\pi$ · $\arg(z^n) = n\arg z + 2k\pi$.
  - $\arg(\bar{z}) = -\arg z$ · $\arg(iz) = \arg z + \frac{\pi}{2}$ (anticlockwise $90^\circ$ rotation!).
- **Polar & Euler Forms:** $z = r(\cos\theta + i\sin\theta) = r e^{i\theta}$, with $e^{i\pi} + 1 = 0$, $i = e^{i\pi/2}$, $-i = e^{-i\pi/2}$.
  - Useful quick conversion (`L05 p4`): $1 + i\sqrt{3} = 2e^{i\pi/3}$, $1 - i\sqrt{3} = 2e^{-i\pi/3}$, $1 + i = \sqrt{2}e^{i\pi/4}$.
- **Principal value of $i^i$ (`L05 p12`):** $i^i = (e^{i\pi/2})^i = e^{-\pi/2}$ (purely REAL!).

---

## 4. Cube Roots of Unity ($\omega$)

**Sources:** `Complex Number-I 05–06` (`L05 p20–p33`, `L06 p3–p12`)

Roots of $x^3 - 1 = 0$: $1,\; \omega = \dfrac{-1 + i\sqrt{3}}{2} = e^{i2\pi/3},\; \omega^2 = \dfrac{-1 - i\sqrt{3}}{2} = e^{-i2\pi/3}$.

| Key Identity | Power / Factorization Trick |
|---|---|
| $1 + \omega + \omega^2 = 0$ | $\omega^{3n} = 1$, $\omega^{3n+1} = \omega$, $\omega^{3n+2} = \omega^2$ |
| $\omega^3 = 1$, $\bar{\omega} = \omega^2$, $\omega = 1/\omega^2$ | Sum of 3 consecutive powers: $\omega^k + \omega^{k+1} + \omega^{k+2} = 0$ |
| $x^2 + x + 1 = (x - \omega)(x - \omega^2)$ | **Check divisibility by $x^2+x+1$ (`L05 p32`, `L06 p8`):** plug **$x = \omega$ and $x = \omega^2$** $\to$ both must give $0$! |
| $x^2 - x + 1 = (x + \omega)(x + \omega^2)$ | Roots are **$-\omega$ and $-\omega^2$** (cube $= -1$!) |
| $a^3 + b^3 = (a+b)(a+b\omega)(a+b\omega^2)$ | $a^3 - b^3 = (a-b)(a-b\omega)(a-b\omega^2)$ |
| $a^2 + b^2 + c^2 - ab - bc - ca = (a+b\omega+c\omega^2)(a+b\omega^2+c\omega)$ | $a^3+b^3+c^3-3abc = (a+b+c)(a+b\omega+c\omega^2)(a+b\omega^2+c\omega)$ |

### **SHORT TRICK — Substituting $x = \omega$ into $f(x^3) + x g(x^3)$ (`L06 p8`)**
If $P(x) = f(x^3) + x g(x^3)$ is divisible by $x^2 + x + 1$, plug $x = \omega$ and $x = \omega^2$: since $\omega^3 = 1$, $f(1) + \omega g(1) = 0$ and $f(1) + \omega^2 g(1) = 0$. Since $f(1), g(1) \in \mathbb{R}$ (or simply subtract the two equations!), **$f(1) = g(1) = 0 \implies P(1) = 0$** immediately!

---

## 5. De Moivre's Theorem (DMT)

**Source:** `Complex Number-I 06 Class Notes.pdf` (`p15–p27`)

- For $n \in \mathbb{Z}$: $(\cos\theta + i\sin\theta)^n = \cos(n\theta) + i\sin(n\theta)$.
- **Cosine Power Recurrence Trick (`L06 p17`):**
  If $x + \dfrac{1}{x} = 2\cos A$, then $x = \cos A \pm i\sin A$, so **$\mathbf{x^n + \dfrac{1}{x^n} = 2\cos(nA)}$** and **$x^n - \dfrac{1}{x^n} = \pm 2i\sin(nA)$**!
- **Watch out for non-standard form!** Before applying DMT to $(\sin\theta + i\cos\theta)^n$, convert to $\cos\left(\frac{\pi}{2}-\theta\right) + i\sin\left(\frac{\pi}{2}-\theta\right)$ first! And ensure the **sign in the middle matches** ($(\cos\theta - i\sin\theta)^n = \cos n\theta - i\sin n\theta$).
