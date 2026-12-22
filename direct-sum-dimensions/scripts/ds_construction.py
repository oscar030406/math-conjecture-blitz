"""Brute-force check of the construction behind the lower bound DS(F x F) >= 3k.

Arguments: k phi ell, and --full for the pseudo-cube and the DS dimension of F. Colours are Z_ell; the phi-subsets K of {0,...,k-1} get the private colours 1, 2, ... and 0 is neutral, so
C(k, phi) < ell is required. B is the set of colourings t in Z_ell^k that give no K its own colour on all of K.
The script computes the largest set R of pairs in B x B that is closed under the moves of the proof (for every
index i and signs s, s', one of (t + s e_i, t') and (t, t' + s' e_i) stays in R) and prints its size. With
--full it also builds the pseudo-cube P on the 3k points (T_i, T_i), (X_i, *), (*, X_i), checks it, and
computes DS(F) by peeling every projection of F."""
import sys, itertools, numpy as np, time
k, phi, ell = map(int, sys.argv[1:4]); t0 = time.time()
Ks = list(itertools.combinations(range(k), phi)); assert len(Ks) < ell, 'need a neutral colour'
col = {K: a+1 for a, K in enumerate(Ks)}
T = np.array(list(itertools.product(range(ell), repeat=k)), dtype=np.int16); N = len(T)
okB = np.ones(N, bool)
for K, c in col.items(): okB &= ~np.all(T[:, K] == c, axis=1)
pw = [ell**(k-1-i) for i in range(k)]
def step(i, s): return np.arange(N) + ((T[:, i]+s) % ell - T[:, i])*pw[i]
st = {(i, s): step(i, s) for i in range(k) for s in (1, -1)}
R = okB[:, None] & okB[None, :]; it = 0
while True:
    new = R.copy(); it += 1
    for i in range(k):
        for s in (1, -1):
            for u in (1, -1): new &= R[st[(i, s)], :] | R[:, st[(i, u)]]
    if (new == R).all(): break
    R = new
print(f'k={k} phi={phi} ell={ell} |B|={okB.sum()}/{N} |R|={R.sum()} neutral start alive={bool(R[0,0])} iters={it} {time.time()-t0:.1f}s', flush=True)
if R.sum() and '--full' in sys.argv:
    # restrict to the component of (0,0) to keep P small
    idx = np.argwhere(R); xs = list(itertools.product((0, 1), repeat=k))
    P = set()
    for a, b in idx:
        for x in xs:
            for y in xs:
                P.add((int(a), x, int(b), y))
    print('|P|', len(P))
    def full(p):
        a, x, b, y = p; ta, tb = T[a], T[b]
        return tuple((int(ta[i]), int(tb[i])) for i in range(k))+tuple(((int(ta[i])+x[i]) % ell, 0) for i in range(k))+tuple((0, (int(tb[i])+y[i]) % ell) for i in range(k))
    Q = {full(p) for p in P}; print('distinct rows', len(Q))
    good = True
    for j in range(3*k):
        c = {}
        for q in Q:
            r = q[:j]+q[j+1:]; c[r] = c.get(r, 0)+1
        good &= min(c.values()) >= 2
    print('P is a pseudo-cube on', 3*k, 'points:', good)
    F = {tuple(z[0] for z in q) for q in Q}; G = {tuple(z[1] for z in q) for q in Q}
    def ds(F, n):
        best = 0
        for s in range(1, n+1):
            hit = False
            for W in itertools.combinations(range(n), s):
                Z = {tuple(f[w] for w in W) for f in F}
                while Z:
                    bad = set()
                    for j in range(s):
                        c = {}
                        for z in Z: c.setdefault(z[:j]+z[j+1:], []).append(z)
                        for l in c.values():
                            if len(l) == 1: bad.add(l[0])
                    if not bad: break
                    Z -= bad
                if Z: hit = True; break
            if not hit: return s-1
        return n
    print('DS(F) =', ds(F, 3*k), ' DS(G) =', ds(G, 3*k), ' bound k+phi-1 =', k+phi-1, f'{time.time()-t0:.1f}s')
