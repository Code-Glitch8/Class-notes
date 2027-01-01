# Structure of Atom — Short Notes

> **Branch:** Physical Chemistry (Class 11 / JEE — Faisal Razaq Sir)  
> **Primary Source PDFs:** `Chemistry/Physical Chemistry/Structure of Atom/Structure of Atom 01` through `15 Class Notes.pdf` (15 lectures, 725 pages)  
> **Cross-chapter spillover:** `Structure of Atom 01 Class Notes.pdf` (`p2–p3`) finishes **Laws of Chemical Combination / Gay-Lussac's Law** (indexed under `Some Basic Concepts of Chemistry`).

---

## 1. Subatomic Particles, Thomson & Rutherford Models

**Sources:** `Structure of Atom 01–04` (`L01 p22–p33`, `L02 p10–p15`, `L03 p6–p32`, `L04 p5–p6`)

- **Cathode rays ($e^-$):** originate **from the cathode**; $e/m$ is **independent** of gas and electrode material.
- **Anode rays (canal rays):** do **NOT** originate from the anode surface (`L01 p33` trap — they form by ionization of gas between electrodes!); $e/m$ **depends** on the gas (largest for $\mathrm{H^+}$!).
- **Quantization of charge:** $q = \pm n e$ ($e = 1.6 \times 10^{-19}\text{ C}$; $n$ must be an **integer** — `L02 p15`!).
- **Nuclear radius:** $R = R_0 A^{1/3}$ with $R_0 \approx 1.33 \times 10^{-15}\text{ m}$ (`1.33 fm`, `L03 p15, p32`). Nucleus diameter $\sim 10^{-13}\text{ cm}$ vs atom $\sim 10^{-8}\text{ cm}$ ($10^5\times$ ratio!).

---

## 2. Electromagnetic Radiation & Planck's Quantum Theory

**Sources:** `Structure of Atom 05–06` (`L05 p23–p24`, `L06 p6–p26`)

- $c = \nu\lambda$ · Wave number $\bar{\nu} = \frac{1}{\lambda}$ · Photon energy $E = h\nu = \frac{hc}{\lambda}$ ($h = 6.626\times 10^{-34}\text{ J}\cdot\text{s}$).
- **JEE Shortcut:** $E\text{ (eV)} = \dfrac{12400}{\lambda\text{ (\AA)}} = \dfrac{1240}{\lambda\text{ (nm)}}$ (`L06 p9, p18`).
- **Power / Bulb Formula (`L06 p13, p17`):** Number of photons emitted per second $n = \dfrac{P\lambda}{hc}$ ($P$ in Watts $= \text{J/s}$).

---

## 3. Bohr's Model (STRICTLY Single-Electron / H-Like Species!)

**Sources:** `Structure of Atom 07–11` (`L07 p18–p31`, `L08 p5–p34`, `L09 p4–p39`, `L10 p4–p39`, `L11 p13–p30`)

Valid ONLY for $\mathrm{H, He^+, Li^{2+}, Be^{3+}, \dots}$ (`1 e⁻`!) with infinite nuclear mass assumption (`L07 p18–p19`):

| Quantity | Formula | Scaling Law |
|---|---|---|
| Angular momentum | $mvr = \dfrac{nh}{2\pi}$ | $\propto n$ |
| Orbit radius | $r_n = 0.529\,\dfrac{n^2}{Z}\;\text{\AA}$ | $\propto n^2 / Z$ |
| Electron speed | $v_n = 2.18 \times 10^6\,\dfrac{Z}{n}\;\text{m/s}$ | $\propto Z / n$ |
| Total energy | $E_n = -13.6\,\dfrac{Z^2}{n^2}\;\text{eV/atom}$ ($-2.18\times 10^{-18}\frac{Z^2}{n^2}\text{ J}$) | $\propto -Z^2 / n^2$ |
| KE & PE relation | $\mathbf{TE = -KE = \dfrac{PE}{2}}$ | $KE > 0,\; PE < 0,\; TE < 0$ |
| Time period / Freq | $T_n \propto \dfrac{n^3}{Z^2}$, $\quad f_n \propto \dfrac{Z^2}{n^3}$ | Watch $Z^2$! |

- **Rydberg Formula:** $\bar{\nu} = \dfrac{1}{\lambda} = R_H Z^2\left(\dfrac{1}{n_1^2} - \dfrac{1}{n_2^2}\right)$ ($R_H = 1.097\times 10^7\text{ m}^{-1}$).
- **Hydrogen Series:** Lyman ($n_1=1$, UV) · Balmer ($n_1=2$, Visible) · Paschen ($n_1=3$, IR) · Brackett ($n_1=4$, IR) · Pfund ($n_1=5$, IR).
- **Faisal Sir's "Khoobsurat Baat" — Forbidden Energy Gaps (`L11 p16–p17`):**
  - Lyman: $10.2 \le E < 13.6\text{ eV}$ · Balmer: $1.89 \le E < 3.4\text{ eV}$ · Paschen: $0.66 \le E < 1.51\text{ eV}$.
  - **"Sannata 1" (`3.4 < E < 10.2 eV`)** and **"Sannata 2" (`1.51 < E < 1.89 eV`)**: **NO photon in the H-emission spectrum can exist here!** (Instant MCQ eliminator!)
- **Unique Spectral Lines (sample of H atoms, `L11 p29–p30`):**
  - From $n \to 1$: $\dfrac{n(n-1)}{2}$ · From $n_2 \to n_1$: $\dfrac{(n_2 - n_1)(n_2 - n_1 + 1)}{2}$.
  - *(For a **SINGLE** atom descending $n \to 1$: max $= n - 1$ photons, NOT $\frac{n(n-1)}{2}$!)*

---

## 4. de Broglie Wavelength & Heisenberg's Uncertainty Principle

**Sources:** `Structure of Atom 12–14` (`L12 p16–p41`, `L13 p8–p21`, `L14 p4–p7`)

- **de Broglie:** $\lambda = \dfrac{h}{mv} = \dfrac{h}{p} = \dfrac{h}{\sqrt{2m\cdot KE}} = \dfrac{h}{\sqrt{2mqV}}$.
  - **Standing-wave Bohr link (`L13 p9, p43`):** $2\pi r_n = n\lambda \implies \mathbf{\lambda = 2\pi a_0 \dfrac{n}{Z}}$ (proportional to $n/Z$!).
  - For an electron accelerated through $V$ volts: $\lambda \approx \dfrac{12.27}{\sqrt{V}}\text{ \AA}$.
- **Heisenberg's Uncertainty Principle:** $\Delta x \cdot \Delta p \ge \dfrac{h}{4\pi} \implies \Delta x \cdot \Delta v \ge \dfrac{h}{4\pi m}$.

---

## 5. Quantum Mechanical Model, Nodes & Electronic Configuration

**Sources:** `Structure of Atom 14–15` (`L14 p11–p12`, `L15 p16–p150`)

- **Four Quantum Numbers:**
  - $n = 1, 2, 3, \dots$ (shell, size, energy) · $l = 0, 1, \dots, n-1$ (subshell shape: $s,p,d,f$) · $m_l = -l \dots +l$ (orientation; $2l+1$ orbitals/subshell) · $m_s = \pm \frac{1}{2}$ (spin).
  - **Total orbitals in shell $n$:** $n^2$ · **Max $e^-$ in shell $n$:** $2n^2$ · **Orbital angular momentum:** $\sqrt{l(l+1)}\,\dfrac{h}{2\pi}$ (`L15 p56`) · **Spin-only magnetic moment:** $\mu = \sqrt{n(n+2)}\text{ BM}$ ($n =$ unpaired $e^-$, `L15 p50`).
- **Nodes (`L15 p117–p139`):**
  - **Radial (spherical) nodes:** $n - l - 1$ · **Angular (planar/conical) nodes:** $l$ · **Total nodes:** $n - 1$.
  - *(Exception reminder: $d_{z^2}$ has $2$ **conical** nodal surfaces, NOT flat planes!)*
- **Degeneracy Trap (`L15 p115`):**
  - **H-atom (1-electron):** energy depends on **$n$ only** ($2s = 2p$, $3s = 3p = 3d$!).
  - **Multi-electron atom:** energy follows **$(n + l)$ Aufbau rule** (lower $n+l$ lower energy; if tied, lower $n$ lower energy!).
- **Pauli Exclusion Principle:** No two $e^-$ in an atom share all 4 identical quantum numbers (max 2 $e^-$ per orbital with opposite spins).
- **Hund's Rule:** Pairing in degenerate orbitals starts only after each orbital gets 1 $e^-$ with parallel spin.
- **Exceptions:** $\mathrm{Cr}\;(Z=24): [\mathrm{Ar}]3d^5 4s^1$; $\mathrm{Cu}\;(Z=29): [\mathrm{Ar}]3d^{10} 4s^1$.
- **Ionization trap:** Remove $e^-$ from **outermost shell ($4s$)** BEFORE $3d$ (e.g., $\mathrm{Fe^{2+}}: [\mathrm{Ar}]3d^6$, `L15 p72`!).
