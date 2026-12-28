// Certificates for the theorem that every set of at most 13 nonzero elements of an abelian group is
// sequenceable. For one size k, this program builds the refinement tree of the section "Sets of at
// most thirteen elements" of the paper for every configuration, and it writes the ordering that it
// chose at every node.
//
// Usage: thirteen_search K THREADS DIR
// It writes DIR/k<K>_p<p><X>.bin for X = A, C, D with p = 0 and X = N with p = 1, ..., (K-1)/2.
// File format: the text line "SEQCERT k=<K> p=<p> X=<X> records=<n>", then one record per node in
// depth-first order (children in the order of their candidates): the depth of the node (1 byte), the
// number of records in its subtree, the node included (4 bytes, little-endian), and the ordering of
// the labels (K bytes).
//
// The program only has to find orderings that make the tree finite, and check_thirteen.cpp checks
// the tree from the orderings alone. At each node the program first looks for an ordering without
// candidates and otherwise for one with few candidates. The files do not depend on the number of
// threads.
#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <climits>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <numeric>
#include <random>
#include <string>
#include <thread>
#include <unordered_map>
#include <vector>

typedef long long ll;
typedef __int128 i128;
const int MAXK = 16;
const long long ORDER_BUDGET = 10000;   // steps of the search for an ordering with few candidates
const long long LEAF_BUDGET = 200000;   // steps of the search for an ordering without candidates
const int SPLIT_DEPTH = 3;              // the subtrees at this depth run as separate tasks
static int K;
typedef std::array<ll, MAXK> Vec;
typedef std::vector<Vec> VecList;

static void fail(const char* msg) { fprintf(stderr, "%s\n", msg); exit(3); }
static inline ll chk(i128 v) {
    if (v > (i128)4000000000000000000LL || v < -(i128)4000000000000000000LL) fail("integer overflow");
    return (ll)v;
}
static ll floordiv(ll a, ll b) { ll q = a / b; if ((a % b != 0) && ((a < 0) != (b < 0))) q--; return q; }
static ll pmod(ll a, ll m) { ll r = a % m; return r < 0 ? r + m : r; }
static void ext_gcd(ll a, ll b, ll& g, ll& x, ll& y) {
    ll x0 = 1, x1 = 0, y0 = 0, y1 = 1, aa = a, bb = b;
    while (bb) { ll q = floordiv(aa, bb); ll t = aa - q * bb; aa = bb; bb = t; t = x0 - q * x1; x0 = x1; x1 = t; t = y0 - q * y1; y0 = y1; y1 = t; }
    if (aa < 0) { aa = -aa; x0 = -x0; y0 = -y0; }
    g = aa; x = x0; y = y0;
}
static ll inv_mod(ll a, ll m) { ll g, x, y; ext_gcd(pmod(a, m), m, g, x, y); return pmod(x, m); }

// ---------- subgroups of Z^k in Hermite normal form ----------
struct Lat { ll r[MAXK][MAXK]; bool has[MAXK]; int rank; };

static void reduceH(Lat& L) {
    for (int p = 0; p < K; p++) {
        if (!L.has[p]) continue;
        if (L.r[p][p] < 0) for (int j = 0; j < K; j++) L.r[p][j] = -L.r[p][j];
        ll d = L.r[p][p];
        for (int q = 0; q < p; q++) {
            if (!L.has[q]) continue;
            ll f = floordiv(L.r[q][p], d);
            if (f) for (int j = 0; j < K; j++) L.r[q][j] = chk((i128)L.r[q][j] - (i128)f * L.r[p][j]);
        }
    }
}
static void insertH(Lat& L, const ll* vin) {   // L := L + Z v
    ll v[MAXK];
    for (int j = 0; j < K; j++) v[j] = vin[j];
    for (int c = 0; c < K; c++) {
        if (v[c] == 0) continue;
        if (L.has[c]) {
            ll a = L.r[c][c], b = v[c], g, x, y;
            ext_gcd(a, b, g, x, y);
            ll nr[MAXK], rem[MAXK];
            for (int j = 0; j < K; j++) {
                nr[j] = chk((i128)x * L.r[c][j] + (i128)y * v[j]);
                rem[j] = chk((i128)(b / g) * L.r[c][j] - (i128)(a / g) * v[j]);
            }
            for (int j = 0; j < K; j++) { L.r[c][j] = nr[j]; v[j] = rem[j]; }
            continue;
        }
        if (v[c] < 0) for (int j = 0; j < K; j++) v[j] = -v[j];
        for (int j = 0; j < K; j++) L.r[c][j] = v[j];
        L.has[c] = true; L.rank++;
        break;
    }
    reduceH(L);
}
static bool containsH(const Lat& L, const ll* win) {
    ll w[MAXK];
    for (int j = 0; j < K; j++) w[j] = win[j];
    for (int c = 0; c < K; c++) {
        if (w[c] == 0) continue;
        if (!L.has[c]) return false;
        ll d = L.r[c][c];
        if (w[c] % d) return false;
        ll q = w[c] / d;
        for (int j = c; j < K; j++) w[j] = chk((i128)w[j] - (i128)q * L.r[c][j]);
    }
    return true;
}

// ---------- the configuration ----------
static int npairs, nbase, P0;
static char conf;
static VecList targets;                          // the list T0 of the paper
static std::vector<std::array<int, MAXK>> startOrders;

static Vec unit(int i) { Vec t{}; t[i] = 1; return t; }
static Vec ones() { Vec t{}; for (int x = 0; x < K; x++) t[x] = 1; return t; }

// Labels: the base 0, ..., nbase-1 in the order of its sequencing, then the label k-1 (A, C, D)
// or the pairs (P0 + 2t, P0 + 2t + 1) (N).
static void makeTargets() {
    targets.clear();
    P0 = K - 2 * npairs;
    nbase = (conf == 'N') ? P0 : K - 1;
    for (int i = 0; i < K; i++) targets.push_back(unit(i));
    for (int i = 0; i < K; i++) for (int j = i + 1; j < K; j++) { Vec t{}; t[i] = 1; t[j] = -1; targets.push_back(t); }
    targets.push_back(ones());
    for (int a = 0; a < nbase; a++) for (int b = a + 2; b <= nbase; b++) {
        if (conf == 'C' && a == 0 && b == nbase) continue;
        Vec t{}; for (int x = a; x < b; x++) t[x] = 1; targets.push_back(t);
    }
    for (int i = 0; i < K; i++) for (int j = i + 1; j < K; j++) {
        if (i >= P0 && j == i + 1 && (i - P0) % 2 == 0) continue;   // one of the pairs
        Vec t{}; t[i] = 1; t[j] = 1; targets.push_back(t);
    }
    if (conf == 'A' || conf == 'D') for (int j = 0; j < K; j++) { Vec t = ones(); t[j] = 0; targets.push_back(t); }
    if (conf == 'A') for (int j = 0; j < K; j++) { Vec t = ones(); t[j] = 2; targets.push_back(t); }
    // first guesses for the orderings: the base order (rotated in configuration C) with the other
    // labels inserted at random places
    startOrders.clear();
    std::mt19937 r2(12345);
    int rots = (conf == 'C' && nbase > 0) ? nbase : 1;
    int reps = std::max(1, 400 / rots);
    for (int r = 0; r < rots; r++) for (int rep = 0; rep < reps; rep++) {
        std::vector<int> o; for (int j = 0; j < nbase; j++) o.push_back((j + r) % nbase);
        for (int x = nbase; x < K; x++) { int pos = r2() % (o.size() + 1); o.insert(o.begin() + pos, x); }
        std::array<int, MAXK> a{}; for (int t = 0; t < K; t++) a[t] = o[t]; startOrders.push_back(a);
    }
    if (npairs == 0 && conf != 'C') {
        for (int pos = 0; pos < K; pos++) {
            std::vector<int> o; for (int j = 0; j < K - 1; j++) { if (j == pos) o.push_back(K - 1); o.push_back(j); }
            if (pos == K - 1) o.push_back(K - 1);
            std::array<int, MAXK> a{}; for (int t = 0; t < K; t++) a[t] = o[t]; startOrders.push_back(a);
        }
    }
}

// The lattice L0 of the root relations; false if it contains a target (no set has this configuration).
static bool rootLattice(Lat& L) {
    memset(&L, 0, sizeof(L));
    for (int t = 0; t < npairs; t++) { Vec w{}; w[P0 + 2 * t] = 1; w[P0 + 2 * t + 1] = 1; insertH(L, w.data()); }
    if (conf == 'C') { Vec v{}; for (int x = 0; x < nbase; x++) v[x] = 1; insertH(L, v.data()); }
    if (conf == 'D') { Vec v = ones(); v[nbase] = 2; insertH(L, v.data()); }
    for (auto& t : targets) if (containsH(L, t.data())) return false;
    return true;
}

// ---------- the quotient Z^k / L in Smith coordinates ----------
struct Elem { ll c[MAXK]; };
struct Quot {
    int nt, dim;               // torsion coordinates first, then free ones
    ll mod[MAXK];
    Elem gen[MAXK];            // images of the unit vectors
    std::vector<Elem> tgt;     // images of the targets
    void norm(Elem& x) const { for (int t = 0; t < nt; t++) x.c[t] = pmod(x.c[t], mod[t]); }
    Elem add(const Elem& x, const Elem& y) const { Elem z; for (int t = 0; t < dim; t++) z.c[t] = x.c[t] + y.c[t]; for (int t = 0; t < nt; t++) if (z.c[t] >= mod[t]) z.c[t] -= mod[t]; return z; }
    bool isZero(const Elem& x) const { for (int t = 0; t < dim; t++) if (x.c[t]) return false; return true; }
    Elem image(const ll* v) const { Elem z; for (int t = 0; t < dim; t++) z.c[t] = 0; for (int i = 0; i < K; i++) if (v[i]) for (int t = 0; t < dim; t++) z.c[t] = chk((i128)z.c[t] + (i128)v[i] * gen[i].c[t]); norm(z); return z; }
    // is tau a multiple of s?
    bool inCyclic(const Elem& tau, const Elem& s) const {
        int f0 = -1;
        for (int t = nt; t < dim; t++) if (s.c[t]) { f0 = t; break; }
        if (f0 >= 0) {
            if (tau.c[f0] % s.c[f0]) return false;
            ll m = tau.c[f0] / s.c[f0];
            for (int t = nt; t < dim; t++) if ((i128)m * s.c[t] != tau.c[t]) return false;
            for (int t = 0; t < nt; t++) if (pmod(chk((i128)m * s.c[t] - tau.c[t]), mod[t])) return false;
            return true;
        }
        for (int t = nt; t < dim; t++) if (tau.c[t]) return false;
        ll r = 0, M = 1;  // the multiplier is r mod M
        for (int t = 0; t < nt; t++) {
            ll d = mod[t];
            ll g = std::gcd(s.c[t], d);
            if (tau.c[t] % g) return false;
            ll dd = d / g;
            if (dd == 1) continue;
            ll rt = (ll)((i128)(tau.c[t] / g) * inv_mod(s.c[t] / g, dd) % dd);
            ll g2 = std::gcd(M, dd);
            if (pmod(rt - r, g2)) return false;
            ll l = (ll)chk((i128)(M / g2) * dd);
            ll dd2 = dd / g2;
            ll u = dd2 > 1 ? (ll)((i128)((rt - r) / g2 % dd2 + dd2) % dd2 * inv_mod((M / g2) % dd2, dd2) % dd2) : 0;
            r = (ll)(((i128)r + (i128)M * u) % l);
            if (r < 0) r += l;
            M = l;
        }
        return true;
    }
    // targets with a nonzero free part, keyed by the primitive direction of the free part
    std::unordered_map<std::string, std::vector<int>> dirMap;
    std::vector<int> torsionT;
    static std::string dirKey(const ll* f, int nf) {
        ll g = 0; for (int t = 0; t < nf; t++) g = std::gcd(g, f[t] < 0 ? -f[t] : f[t]);
        int first = 0; while (first < nf && f[first] == 0) first++;
        ll sg = (f[first] < 0) ? -1 : 1;
        std::string key; key.resize(nf * sizeof(ll));
        for (int t = 0; t < nf; t++) { ll v = sg * f[t] / g; memcpy(&key[t * sizeof(ll)], &v, sizeof(ll)); }
        return key;
    }
    void buildIndex() {
        dirMap.clear(); torsionT.clear();
        int nf = dim - nt;
        for (int i = 0; i < (int)tgt.size(); i++) {
            const Elem& t = tgt[i];
            bool fz = true; for (int u = nt; u < dim; u++) if (t.c[u]) { fz = false; break; }
            if (fz) torsionT.push_back(i);
            else dirMap[dirKey(t.c + nt, nf)].push_back(i);
        }
    }
    bool consistent(const Elem& s) const {  // L + Z v avoids every target, where s is the image of v
        int nf = dim - nt;
        bool fz = true; for (int u = nt; u < dim; u++) if (s.c[u]) { fz = false; break; }
        if (fz) { for (int i : torsionT) if (inCyclic(tgt[i], s)) return false; return true; }
        auto it = dirMap.find(dirKey(s.c + nt, nf));
        if (it == dirMap.end()) return true;
        for (int i : it->second) if (inCyclic(tgt[i], s)) return false;
        return true;
    }
};

static void buildQuot(const Lat& L, const VecList& extra, Quot& Q) {
    // the rows of L (rank r) in diagonal form by row and column operations; V records the columns
    int r = 0;
    ll A[MAXK][MAXK], V[MAXK][MAXK];
    for (int c = 0; c < K; c++) if (L.has[c]) { for (int j = 0; j < K; j++) A[r][j] = L.r[c][j]; r++; }
    for (int i = 0; i < K; i++) for (int j = 0; j < K; j++) V[i][j] = (i == j);
    for (int t = 0; t < r; t++) {
        while (true) {
            int bi = -1, bj = -1; ll bv = 0;
            for (int i = t; i < r; i++) for (int j = t; j < K; j++) if (A[i][j]) { ll av = A[i][j] < 0 ? -A[i][j] : A[i][j]; if (bi < 0 || av < bv) { bi = i; bj = j; bv = av; } }
            if (bi != t) for (int j = 0; j < K; j++) std::swap(A[t][j], A[bi][j]);
            if (bj != t) { for (int i = 0; i < r; i++) std::swap(A[i][t], A[i][bj]); for (int i = 0; i < K; i++) std::swap(V[i][t], V[i][bj]); }
            ll p = A[t][t];
            bool clean = true;
            for (int i = t + 1; i < r; i++) {
                ll q = floordiv(A[i][t], p);
                if (q) for (int j = t; j < K; j++) A[i][j] = chk((i128)A[i][j] - (i128)q * A[t][j]);
                if (A[i][t]) clean = false;
            }
            for (int j = t + 1; j < K; j++) {
                ll q = floordiv(A[t][j], p);
                if (q) { for (int i = 0; i < r; i++) A[i][j] = chk((i128)A[i][j] - (i128)q * A[i][t]); for (int i = 0; i < K; i++) V[i][j] = chk((i128)V[i][j] - (i128)q * V[i][t]); }
                if (A[t][j]) clean = false;
            }
            if (clean) break;
        }
    }
    int cols[MAXK]; Q.nt = 0; Q.dim = 0;
    for (int t = 0; t < r; t++) { ll d = A[t][t] < 0 ? -A[t][t] : A[t][t]; if (d > 1) { Q.mod[Q.nt++] = d; cols[Q.dim++] = t; } }
    for (int t = r; t < K; t++) cols[Q.dim++] = t;
    for (int i = 0; i < K; i++) { for (int t = 0; t < Q.dim; t++) Q.gen[i].c[t] = V[i][cols[t]]; Q.norm(Q.gen[i]); }
    Q.tgt.clear();
    for (auto& t : targets) Q.tgt.push_back(Q.image(t.data()));
    for (auto& t : extra) Q.tgt.push_back(Q.image(t.data()));
    Q.buildIndex();
}

// ---------- the choice of an ordering ----------
// The sum of an interval depends only on its set of labels, so the status of each interval is
// cached by its label mask: 2 = the sum lies in L, 1 = a candidate, 0 = L + Z v contains a target.
struct MaskMemo {
    const Quot* Q;
    int8_t* st;
    MaskMemo(const Quot* q, int8_t* buf) : Q(q), st(buf) { memset(st, -1, (size_t)1 << K); }
    inline int get(uint32_t m) {
        int8_t v = st[m];
        if (v >= 0) return v;
        Elem e; for (int t = 0; t < Q->dim; t++) e.c[t] = 0;
        for (uint32_t r = m; r; r &= r - 1) e = Q->add(e, Q->gen[__builtin_ctz(r)]);
        v = Q->isZero(e) ? 2 : (Q->consistent(e) ? 1 : 0);
        st[m] = v;
        return v;
    }
};

// branch and bound for an ordering with fewer than `best` candidates
struct BB {
    MaskMemo* mm;
    int order[MAXK], bestOrder[MAXK];
    uint32_t pm[MAXK + 1];
    uint32_t usedMask;
    int best; long long budget;
    void init() { usedMask = 0; pm[0] = 0; }
    void run(int n, int cost) {
        if (cost >= best || budget <= 0) return;
        budget--;
        if (n == K) { best = cost; memcpy(bestOrder, order, sizeof(int) * K); return; }
        int oi[MAXK], oa[MAXK], no = 0;
        const uint32_t full = (1u << K) - 1;
        for (int i = 0; i < K; i++) {
            if (usedMask >> i & 1) continue;
            uint32_t nm = pm[n] | (1u << i);
            int add = 0; bool ok = true;
            if (n + 1 < K) {
                // the intervals that end at the new position (not the last position)
                for (int s0 = 0; s0 <= n - 1; s0++) {
                    int v = mm->get(nm & ~pm[s0]);
                    if (v == 2) { ok = false; break; }
                    add += v;
                }
                // the interval after the new position is the complement of the new prefix
                if (ok && n + 1 <= K - 2) {
                    int v = mm->get(full & ~nm);
                    if (v == 2) ok = false; else add += v;
                }
            }
            if (!ok || cost + add >= best) continue;
            oi[no] = i; oa[no] = add; no++;
        }
        int idx[MAXK]; for (int t = 0; t < no; t++) idx[t] = t;
        std::stable_sort(idx, idx + no, [&](int x, int y) { return oa[x] < oa[y]; });
        for (int u = 0; u < no; u++) {
            int t = idx[u];
            usedMask |= 1u << oi[t]; order[n] = oi[t]; pm[n + 1] = pm[n] | (1u << oi[t]);
            run(n + 1, cost + oa[t]);
            usedMask &= ~(1u << oi[t]);
            if (best == 0 || budget <= 0) return;
        }
    }
};

// exhaustive search for an ordering without candidates, filled from both ends: with a left part of
// length a and a right part of length b, every interval that contains the whole middle is known
struct ZS {
    MaskMemo* mm;
    uint32_t full;
    int left[MAXK], right[MAXK]; int a = 0, b = 0;
    uint32_t pl[MAXK + 1], sr[MAXK + 1];
    long long budget;
    int out[MAXK];
    inline bool okLeft(int x, uint32_t& nm) {
        nm = pl[a] | (1u << x);
        for (int i1 = 0; i1 < a; i1++) if (mm->get(nm & ~pl[i1]) != 0) return false;
        for (int j = 0; j <= b; j++) { uint32_t m = full & ~nm & ~sr[j]; if (__builtin_popcount(m) < 2) continue; if (mm->get(m) != 0) return false; }
        return true;
    }
    inline bool okRight(int y, uint32_t& nm) {
        nm = sr[b] | (1u << y);
        for (int j1 = 0; j1 < b; j1++) if (mm->get(nm & ~sr[j1]) != 0) return false;
        for (int i = 0; i <= a; i++) { uint32_t m = full & ~nm & ~pl[i]; if (__builtin_popcount(m) < 2) continue; if (mm->get(m) != 0) return false; }
        return true;
    }
    bool run() {
        if (budget <= 0) return false;
        budget--;
        if (a + b == K) {
            for (int i = 0; i < a; i++) out[i] = left[i];
            for (int j = 0; j < b; j++) out[K - 1 - j] = right[j];
            return true;
        }
        uint32_t used = pl[a] | sr[b];
        int candL[MAXK], nL = 0, candR[MAXK], nR = 0; uint32_t mL[MAXK], mR[MAXK];
        if (a <= b) {
            for (int x = 0; x < K; x++) if (!(used >> x & 1)) { uint32_t nm; if (okLeft(x, nm)) { candL[nL] = x; mL[nL] = nm; nL++; } }
            for (int c = 0; c < nL; c++) {
                left[a] = candL[c]; pl[a + 1] = mL[c]; a++;
                bool r = run();
                a--;
                if (r) return true;
                if (budget <= 0) return false;
            }
        } else {
            for (int y = 0; y < K; y++) if (!(used >> y & 1)) { if (a == 1 && b == 0 && y < left[0]) continue; uint32_t nm; if (okRight(y, nm)) { candR[nR] = y; mR[nR] = nm; nR++; } }
            for (int c = 0; c < nR; c++) {
                // an ordering and its reverse have the same intervals: the first right label exceeds the first left label
                if (b == 0 && a >= 1 && candR[c] < left[0]) continue;
                right[b] = candR[c]; sr[b + 1] = mR[c]; b++;
                bool r = run();
                b--;
                if (r) return true;
                if (budget <= 0) return false;
            }
        }
        return false;
    }
};

static int scoreOrder(MaskMemo& mm, const int* ord) {
    uint32_t pm[MAXK + 1]; pm[0] = 0;
    for (int j = 0; j < K; j++) pm[j + 1] = pm[j] | (1u << ord[j]);
    int c = 0;
    for (int i = 0; i < K; i++) for (int j = i + 2; j <= K; j++) {
        if (i == 0 && j == K) continue;
        int v = mm.get(pm[j] & ~pm[i]);
        if (v == 2) return INT_MAX;
        c += v;
    }
    return c;
}

// Choose an ordering for the node (L, extra) and list its candidates in the order of the paper.
static void chooseOrdering(const Lat& L, const VecList& extra, int8_t* memo, int* ord, VecList& cands) {
    Quot Q; buildQuot(L, extra, Q);
    for (auto& t : Q.tgt) if (Q.isZero(t)) fail("a target lies in the lattice of a node");
    MaskMemo mm(&Q, memo);
    int best = INT_MAX;
    for (auto& io : startOrders) {
        int c = scoreOrder(mm, io.data());
        if (c < best) { best = c; memcpy(ord, io.data(), sizeof(int) * K); }
    }
    if (best > 0) {
        ZS z; z.mm = &mm; z.full = (1u << K) - 1; z.pl[0] = 0; z.sr[0] = 0; z.budget = LEAF_BUDGET;
        if (z.run()) { best = 0; memcpy(ord, z.out, sizeof(int) * K); }
    }
    if (best > 0) {
        BB bb; bb.mm = &mm; bb.init(); bb.best = best; bb.budget = ORDER_BUDGET;
        bb.run(0, 0);
        if (bb.best < best) { best = bb.best; memcpy(ord, bb.bestOrder, sizeof(int) * K); }
        if (best == INT_MAX) {   // no valid ordering found within the budget: search without a budget
            bb.init(); bb.budget = LLONG_MAX; bb.best = INT_MAX; bb.run(0, 0);
            if (bb.best == INT_MAX) fail("a node has no ordering without an interval in its lattice");
            memcpy(ord, bb.bestOrder, sizeof(int) * K);
        }
    }
    cands.clear();
    uint32_t pm[MAXK + 1]; pm[0] = 0;
    for (int j = 0; j < K; j++) pm[j + 1] = pm[j] | (1u << ord[j]);
    for (int i = 0; i < K; i++) for (int j = i + 2; j <= K; j++) {
        if (i == 0 && j == K) continue;
        if (mm.get(pm[j] & ~pm[i]) == 1) {
            Vec v{};
            for (int t = i; t < j; t++) v[ord[t]] = 1;
            cands.push_back(v);
        }
    }
}

// ---------- the tree ----------
struct Node { Lat L; VecList extra; };

// The children of a node: candidate r gives the child (L + Z c_r, extra + c_1 .. c_{r-1}) unless
// L + Z c_r contains an earlier candidate.
static void children(const Node& nd, const VecList& cands, std::vector<Node>& kids) {
    for (size_t r = 0; r < cands.size(); r++) {
        Node c; c.L = nd.L; insertH(c.L, cands[r].data());
        bool skipped = false;
        for (size_t q = 0; q < r; q++) if (containsH(c.L, cands[q].data())) { skipped = true; break; }
        if (skipped) continue;
        c.extra = nd.extra;
        c.extra.insert(c.extra.end(), cands.begin(), cands.begin() + r);
        kids.push_back(std::move(c));
    }
}

struct Records { std::vector<uint8_t> bytes; uint32_t count = 0; };

static size_t putRecord(Records& out, int depth, uint32_t size, const int* ord) {
    if (depth > 255) fail("tree too deep for the file format");
    size_t at = out.bytes.size();
    out.bytes.push_back((uint8_t)depth);
    for (int b = 0; b < 4; b++) out.bytes.push_back((uint8_t)(size >> (8 * b)));
    for (int t = 0; t < K; t++) out.bytes.push_back((uint8_t)ord[t]);
    out.count++;
    return at;
}
static void setSize(Records& out, size_t at, uint32_t size) {
    for (int b = 0; b < 4; b++) out.bytes[at + 1 + b] = (uint8_t)(size >> (8 * b));
}

static void dfs(const Node& nd, int depth, int8_t* memo, Records& out) {
    int ord[MAXK]; VecList cands;
    chooseOrdering(nd.L, nd.extra, memo, ord, cands);
    uint32_t first = out.count;
    size_t at = putRecord(out, depth, 0, ord);
    std::vector<Node> kids; children(nd, cands, kids);
    for (auto& c : kids) dfs(c, depth + 1, memo, out);
    setSize(out, at, out.count - first);
}

template <class F> static void parallelFor(size_t n, int threads, F f) {
    std::atomic<size_t> next(0);
    std::vector<std::thread> pool;
    for (int t = 0; t < threads; t++) pool.emplace_back([&]() {
        std::vector<int8_t> memo((size_t)1 << K);
        for (size_t i; (i = next.fetch_add(1)) < n;) f(i, memo.data());
    });
    for (auto& th : pool) th.join();
}

// The levels above SPLIT_DEPTH are expanded level by level; the subtrees below them run as tasks.
struct Top { Node node; int depth = 0; int ord[MAXK] = {}; std::vector<int> kids; bool task = false; Records rec; uint32_t size = 0; };

static uint32_t subtreeSize(std::vector<Top>& tops, int i) {
    Top& t = tops[i];
    if (t.task) return t.size = t.rec.count;
    uint32_t s = 1;
    for (int c : t.kids) s += subtreeSize(tops, c);
    return t.size = s;
}
static void writeTree(FILE* f, std::vector<Top>& tops, int i) {
    Top& t = tops[i];
    if (t.task) { fwrite(t.rec.bytes.data(), 1, t.rec.bytes.size(), f); return; }
    Records one; putRecord(one, t.depth, t.size, t.ord);
    fwrite(one.bytes.data(), 1, one.bytes.size(), f);
    for (int c : t.kids) writeTree(f, tops, c);
}

static uint32_t buildAndWrite(const Lat& root, int threads, const std::string& path) {
    std::vector<Top> tops(1);
    tops[0].node.L = root; tops[0].depth = 0;
    std::vector<int> level{0};
    for (int d = 0; d < SPLIT_DEPTH && !level.empty(); d++) {
        std::vector<std::vector<Node>> kidsOf(level.size());
        parallelFor(level.size(), threads, [&](size_t i, int8_t* memo) {
            Top& t = tops[level[i]];
            VecList cands;
            chooseOrdering(t.node.L, t.node.extra, memo, t.ord, cands);
            children(t.node, cands, kidsOf[i]);
            t.node = Node();
        });
        std::vector<int> next;
        for (size_t i = 0; i < level.size(); i++)
            for (auto& c : kidsOf[i]) {
                tops[level[i]].kids.push_back((int)tops.size());
                Top t; t.node = std::move(c); t.depth = d + 1;
                tops.push_back(std::move(t));
                next.push_back((int)tops.size() - 1);
            }
        level.swap(next);
    }
    for (int i : level) tops[i].task = true;
    parallelFor(level.size(), threads, [&](size_t i, int8_t* memo) {
        Top& t = tops[level[i]];
        dfs(t.node, t.depth, memo, t.rec);
        t.node = Node();
    });
    uint32_t n = subtreeSize(tops, 0);
    FILE* f = fopen(path.c_str(), "wb");
    if (!f) fail("cannot write the certificate file");
    fprintf(f, "SEQCERT k=%d p=%d X=%c records=%u\n", K, npairs, conf, n);
    writeTree(f, tops, 0);
    if (fclose(f) != 0) fail("cannot write the certificate file");
    return n;
}

int main(int argc, char** argv) {
    if (argc != 4) { fprintf(stderr, "usage: thirteen_search K THREADS DIR\n"); return 2; }
    K = atoi(argv[1]);
    int threads = std::max(1, atoi(argv[2]));
    std::string dir = argv[3];
    if (K < 3 || K >= MAXK) { fprintf(stderr, "need 3 <= K <= %d\n", MAXK - 1); return 2; }
    std::vector<std::pair<int, char>> configs{{0, 'A'}, {0, 'C'}, {0, 'D'}};
    for (int p = 1; p <= (K - 1) / 2; p++) configs.push_back({p, 'N'});
    for (auto& [p, X] : configs) {
        npairs = p; conf = X;
        makeTargets();
        Lat root;
        if (!rootLattice(root)) { printf("k=%d p=%d X=%c: impossible, the root lattice contains a target\n", K, p, X); continue; }
        auto t0 = std::chrono::steady_clock::now();
        char name[64]; snprintf(name, sizeof name, "/k%d_p%d%c.bin", K, p, X);
        uint32_t n = buildAndWrite(root, threads, dir + name);
        double secs = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
        printf("k=%d p=%d X=%c: %u records, %.1f s\n", K, p, X, n, secs);
        fflush(stdout);
    }
    return 0;
}
