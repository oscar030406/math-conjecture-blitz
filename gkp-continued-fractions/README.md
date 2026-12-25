# Continued fractions for the GKP families 9a and 9b

The Graham–Knuth–Patashnik recurrence is $T(n,k)=(\alpha n+\beta k+\gamma)T(n-1,k)+(\alpha'n+\beta'k+\gamma')T(n-1,k-1)$ with $T(0,k)=\delta_{k0}$. Salas and Sokal studied the generating function $f(x,t)=\sum_n P_n(x)t^n$ of its row polynomials $P_n(x)=\sum_kT(n,k)x^k$. They conjectured a T-fraction and an equivalent J-fraction for two dual families, 9a with $\mu=(0,\beta,(\kappa+1)\beta,-\hat\alpha',2\hat\alpha',\kappa\hat\alpha')$ and 9b with $\mu=(\alpha,-2\alpha,\kappa\alpha,\alpha',-\alpha',(\kappa+1)\alpha')$ ([Electron. J. Combin. 28(2) (2021) #P2.18, Conjectures 5.5 and 5.6](https://arxiv.org/abs/2008.03070)).

**Result.**

1. Both conjectures hold. For family 9a, $f$ equals the J-fraction with $e_n=(\kappa+2n+1)(\beta+\hat\alpha'x)$ and $f_n=n(\kappa+n)(\hat\alpha'x)^2$, and the T-fraction with $c_{2k-1}=(\kappa+k)\hat\alpha'x$, $c_{2k}=k\hat\alpha'x$, $d_{2k-1}=(\kappa+2k-1)\beta$ and $d_{2k}=0$. Family 9b follows by duality.
2. The main step is the identity $P_n(x)=\sum_j Z(n,j)\,(\hat\alpha'x)^{2j}(\beta+\hat\alpha'x)^{n-2j}$ for family 9a, where $Z(n,j)=(2j+\kappa+1)Z(n-1,j)+(n-2j+1)Z(n-1,j-1)$. For $\kappa=0$ and $\kappa=1$, $Z(n,j)$ counts permutations by left peaks and by interior peaks. Zhu proved the J-fraction of this triangle ([Adv. Appl. Math. 130 (2021), (4.10)](https://arxiv.org/abs/2007.14924)), and the identity turns it into the conjectured J-fraction.
3. Hence the row polynomials are coefficientwise Hankel-totally positive, and every $T(n,k)$ is a polynomial with nonnegative integer coefficients in the parameters, although the recurrence has coefficients of both signs. The identity in item 2 also shows the nonnegativity directly.
4. A second proof, independent of Zhu's result, uses the exponential generating function of family 9a. It is a special case of a closed form of Maier ([Adv. Appl. Math. 146 (2023), Theorem 6.2](https://arxiv.org/abs/2207.10224)), which the paper proves again in formal power series.
5. The family $\alpha=0$, $\beta'=-2\alpha'$ with $\beta\alpha'\ne0$ contains the members of family 9a with $\beta\hat\alpha'\ne0$ and becomes a plane after scaling. On this plane the generating function has a J-fraction with coefficients polynomial in $x$ exactly on three lines, which answers Problem 6.2 of Salas and Sokal on this family. The J-fractions on the three lines are Zhu's J-fraction in three forms.

On 25 December 2026 I searched aiXiv, arXiv, Zenodo, GitHub and the web for proofs of the two conjectures and found none.

**Paper.** [English](docs/continued-fractions.pdf), [Chinese](docs/continued-fractions-zh.pdf), [aiXiv:2612.10712](https://aixiv.online/abs/2612.10712).

There is no Lean proof. The proof works with formal power series in $t$ over polynomials in $x$ and $\kappa$, with derivatives in both variables, and with infinite continued fractions of such series. Mathlib has no continued fractions of this kind.

## Program

```sh
python scripts/verify.py
```

The program uses only the Python standard library and runs in about 3 seconds with Python 3.13 (it writes `h` for $\hat\alpha'$ and `l` for $\ell$). With $\beta=\hat\alpha'=1$ and 31 values of $\kappa$ it checks, in exact arithmetic and for all rows $n\le30$, the identity with Zhu's triangle, Zhu's J-fraction for that triangle, the closed form of the exponential generating function, the J-fractions and T-fractions of both families, and the duality between them. Both sides of each identity are polynomials of degree at most $n$ in $\kappa$, so this proves them for all $\kappa$ and $n\le30$. It then repeats these checks for $n\le14$ at 20 random integer points $(\beta,\hat\alpha',\kappa)$, and checks Zhu's J-fraction at 20 random integer points $(a_1,a_2,b_0)$. For the plane it checks the J-fractions on the three lines and on their duals, and the change of variables between two of the lines. Finally it checks the paper's formula $e_1=P_1+2\ell+qG'/G$ for the coefficient $e_1$ of the J-fraction, where $\ell=\alpha+\alpha'x$, $q=x(\beta+\beta'x)$ and $G=P_2-P_1^2$, at 20 random parameter points, and that $e_1$ is a polynomial on the three lines and is not one at 20 random points off them. The output ends with

```text
The coefficient e_1:
  e_0 = P_1, f_1 = G, e_1 = P_1+2l+qG'/G at 20 random (mu, x)  ok
  polynomial at the 36 points with gamma != 0 above            ok
  not polynomial at 20 random points off the lines             ok
All checks passed (2.9 s).
```

With `--rows 40` the program checks the rows $n\le40$ in about 11 seconds.
