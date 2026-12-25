# Continued fractions for the GKP families 9a and 9b

The Graham–Knuth–Patashnik recurrence is $T(n,k)=(\alpha n+\beta k+\gamma)T(n-1,k)+(\alpha'n+\beta'k+\gamma')T(n-1,k-1)$ with $T(0,k)=\delta_{k0}$. Salas and Sokal studied the generating function $f(x,t)=\sum_n P_n(x)t^n$ of its row polynomials $P_n(x)=\sum_kT(n,k)x^k$. They conjectured a T-fraction and an equivalent J-fraction for two dual families, 9a with $\mu=(0,\beta,(\kappa+1)\beta,-\hat\alpha',2\hat\alpha',\kappa\hat\alpha')$ and 9b with $\mu=(\alpha,-2\alpha,\kappa\alpha,\alpha',-\alpha',(\kappa+1)\alpha')$ ([Electron. J. Combin. 28(2) (2021) #P2.18, Conjectures 5.5 and 5.6](https://arxiv.org/abs/2008.03070)).

**Result.**

1. Both conjectures hold. For family 9a, $f$ equals the J-fraction with $e_n=(\kappa+2n+1)(\beta+\hat\alpha'x)$ and $f_n=n(\kappa+n)(\hat\alpha'x)^2$, and the T-fraction with $c_{2k-1}=(\kappa+k)\hat\alpha'x$, $c_{2k}=k\hat\alpha'x$, $d_{2k-1}=(\kappa+2k-1)\beta$ and $d_{2k}=0$. Family 9b follows by duality.
2. Hence the row polynomials are coefficientwise Hankel-totally positive, and every $T(n,k)$ is a polynomial with nonnegative integer coefficients in the parameters, although the recurrence has coefficients of both signs.
3. In the plane $\alpha=0$, $\beta'=-2\alpha'$ with $\beta\alpha'\ne0$, which contains family 9a, the J-fractions whose $e_n$ and $f_n/n$ are affine in $n$ occur exactly on three lines. This answers part of Problem 6.2 of Salas and Sokal.

The exponential generating function of family 9a is a special case of a closed form of Maier ([Adv. Appl. Math. 146 (2023), Theorem 6.2](https://arxiv.org/abs/2207.10224)). The paper proves it again in formal power series and derives the continued fractions from it. On 25 December 2026 I searched aiXiv, arXiv, Zenodo, GitHub and the web for proofs of the two conjectures and found none.

**Paper.** [English](docs/continued-fractions.pdf), [Chinese](docs/continued-fractions-zh.pdf).

There is no Lean proof. The proof works with formal power series in $t$ over polynomials in $x$ and $\kappa$, with derivatives in both variables, and with infinite continued fractions of such series. Mathlib has no continued fractions of this kind.

## Program

```sh
python scripts/verify.py
```

The program uses only the Python standard library and runs in about 4 seconds with Python 3.13. It checks, in exact arithmetic and for all rows $n\le30$, the closed form of the exponential generating function, the J-fractions and T-fractions of both families, and the duality between them, with $\beta=\hat\alpha'=1$ and 31 values of $\kappa$ (the program writes `h` for $\hat\alpha'$). Both sides of each identity are polynomials of degree at most $n$ in $\kappa$, so this proves them for all $\kappa$ and $n\le30$. It then repeats these checks for $n\le14$ at 20 random integer points $(\beta,\hat\alpha',\kappa)$. Finally it checks the J-fractions on the three lines of Theorem 5.4, and that 20 random points off the lines have no J-fraction of that form. The output ends with

```text
  J-fraction on the line gamma + 2 gamma' = 1    ok
  20 random points off the lines: not Meixner    ok
All checks passed (3.6 s).
```

With `--rows 40` the program checks the rows $n\le40$ in about 15 seconds.
