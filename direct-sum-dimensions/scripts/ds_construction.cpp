// Exhaustive check of the construction of Section 3.2 for small parameters.
// Build: g++ -O2 -std=c++20 -o ds_construction ds_construction.cpp. No arguments; a few seconds.
//
// Labels are Z_ell, the neutral colour is 0, and the c-th phi-subset of [k] has the private colour c + 1.
// B is the set of colourings t in Z_ell^k that give no phi-set its private colour at all of its indices, and
// F is the class of Section 3.2 on the colour points tau_i and follower points xi_i (the base point, where every
// function is 0, lies in no DS-shattered set).
//
// Part 1 (Lemma 3.3). DS(F) is computed exactly and compared with k + phi - 1. A set W of points is DS-shattered
// iff repeatedly deleting the patterns of F|_W that have no neighbour in some direction of W leaves a nonempty set
// (the largest pseudo-cube inside F|_W survives the deletions, and what survives is a pseudo-cube). Sets are tried
// from the largest size down, so every larger set has been ruled out when the first shattered set is found.
//
// Part 2 (Theorem 3.5, cases with k < h (phi - h)). R is the largest set of pairs (t, t') in B x B such that for
// every pair in R, every index i and all signs s, s' in {-1, +1}, the pair (t + s e_i, t') or the pair
// (t, t' + s' e_i) lies in R. It is found by deleting failing pairs with a work list. The pattern set P of the proof
// (pairs in R with all legal followers) is a pseudo-cube on the 3k points (tau_i, tau_i), (xi_i, *), (*, xi_i)
// exactly when R is nonempty; the program also checks every move of P directly.
#include <cstdio>
#include <map>
#include <set>
#include <vector>
using namespace std;

struct Case {
    int k, phi, ell;
    int N;                       // number of colourings, ell^k
    vector<vector<int>> digit;   // digit[t][i] = t_i
    vector<int> power;           // ell^i
    vector<char> inB;

    Case(int k_, int phi_, int ell_) : k(k_), phi(phi_), ell(ell_) {
        N = 1;
        for (int i = 0; i < k; i++) N *= ell;
        power.assign(k, 1);
        for (int i = 1; i < k; i++) power[i] = power[i - 1] * ell;
        digit.assign(N, vector<int>(k));
        for (int t = 0; t < N; t++)
            for (int i = 0, x = t; i < k; i++, x /= ell) digit[t][i] = x % ell;
        vector<vector<int>> sets;  // the phi-subsets of [k]
        for (int m = 0; m < (1 << k); m++)
            if (__builtin_popcount(m) == phi) {
                vector<int> K;
                for (int i = 0; i < k; i++)
                    if (m >> i & 1) K.push_back(i);
                sets.push_back(K);
            }
        if ((int)sets.size() + 1 > ell) {
            printf("ell = %d is too small for %zu private colours\n", ell, sets.size());
            N = 0;
            return;
        }
        inB.assign(N, 1);
        for (int t = 0; t < N; t++)
            for (size_t c = 0; c < sets.size(); c++) {
                bool complete = true;
                for (int i : sets[c]) complete &= digit[t][i] == (int)c + 1;
                if (complete) inB[t] = 0;
            }
    }

    int step(int t, int i, int s) const {  // t with t_i replaced by t_i + s (mod ell)
        int d = digit[t][i], e = ((d + s) % ell + ell) % ell;
        return t + (e - d) * power[i];
    }

    // Value of f_{t,x} at point c: c < k is the colour point tau_c, c >= k the follower point xi_{c-k};
    // the follower vector is given by the bits of up: x_i = t_i + (bit i of up).
    int value(int t, int up, int c) const {
        return c < k ? digit[t][c] : (digit[t][c - k] + (up >> (c - k) & 1)) % ell;
    }

    bool shattered(int mask) const {
        vector<int> W;
        for (int c = 0; c < 2 * k; c++)
            if (mask >> c & 1) W.push_back(c);
        set<vector<int>> Z;
        for (int t = 0; t < N; t++)
            if (inB[t])
                for (int up = 0; up < (1 << k); up++) {
                    vector<int> z;
                    for (int c : W) z.push_back(value(t, up, c));
                    Z.insert(z);
                }
        for (bool changed = true; changed && !Z.empty();) {
            changed = false;
            for (size_t j = 0; j < W.size(); j++) {
                map<vector<int>, int> line;  // patterns with coordinate j blanked out
                for (auto& z : Z) {
                    auto y = z;
                    y[j] = -1;
                    line[y]++;
                }
                for (auto it = Z.begin(); it != Z.end();) {
                    auto y = *it;
                    y[j] = -1;
                    if (line[y] == 1) {
                        it = Z.erase(it);
                        changed = true;
                    } else {
                        ++it;
                    }
                }
            }
        }
        return !Z.empty();
    }

    int ds() const {
        for (int size = 2 * k; size > 0; size--)
            for (int mask = 0; mask < (1 << (2 * k)); mask++)
                if (__builtin_popcount(mask) == size && shattered(mask)) return size;
        return 0;
    }

    long long productCheck() const {  // |R|, or -1 if a move of P fails
        vector<char> R((size_t)N * N);
        vector<pair<int, int>> work;
        for (int a = 0; a < N; a++)
            for (int b = 0; b < N; b++) {
                R[(size_t)a * N + b] = inB[a] && inB[b];
                if (!R[(size_t)a * N + b]) work.push_back({a, b});
            }
        auto in = [&](int a, int b) { return R[(size_t)a * N + b] != 0; };
        auto fails = [&](int a, int b) {
            for (int i = 0; i < k; i++)
                for (int s = -1; s <= 1; s += 2)
                    for (int u = -1; u <= 1; u += 2)
                        if (!in(step(a, i, s), b) && !in(a, step(b, i, u))) return true;
            return false;
        };
        while (!work.empty()) {  // a deleted pair can only make its neighbours fail
            auto [a, b] = work.back();
            work.pop_back();
            for (int i = 0; i < k; i++)
                for (int s = -1; s <= 1; s += 2) {
                    int q[2][2] = {{step(a, i, s), b}, {a, step(b, i, s)}};
                    for (auto& p : q)
                        if (in(p[0], p[1]) && fails(p[0], p[1])) {
                            R[(size_t)p[0] * N + p[1]] = 0;
                            work.push_back({p[0], p[1]});
                        }
                }
        }
        long long size = 0;
        for (int a = 0; a < N; a++)
            for (int b = 0; b < N; b++)
                if (in(a, b)) {
                    size++;
                    // the move at (tau_i, tau_i) for every choice of the followers x_i = t_i + e, x'_i = t'_i + g
                    for (int i = 0; i < k; i++)
                        for (int e = 0; e < 2; e++)
                            for (int g = 0; g < 2; g++) {
                                int a2 = step(a, i, e ? 1 : -1), b2 = step(b, i, g ? 1 : -1);
                                int x = (digit[a][i] + e) % ell, y = (digit[b][i] + g) % ell;
                                bool legal = (x == digit[a2][i] || x == (digit[a2][i] + 1) % ell) &&
                                             (y == digit[b2][i] || y == (digit[b2][i] + 1) % ell);
                                if (!legal || !(in(a2, b) || in(a, b2))) return -1;
                            }
                }
        return size;
    }
};

int main() {
    printf("Part 1: DS dimension of the class F (Lemma 3.3)\n");
    int part1[][3] = {{3, 2, 4}, {3, 3, 3}, {4, 2, 7}, {4, 3, 5}, {5, 5, 2}};
    for (auto& p : part1) {
        Case C(p[0], p[1], p[2]);
        if (!C.N) return 1;
        int d = C.ds();
        printf("  k = %d, phi = %d, ell = %d: DS(F) = %d, bound k + phi - 1 = %d\n", p[0], p[1], p[2], d, p[0] + p[1] - 1);
        if (d > p[0] + p[1] - 1) return 1;
    }
    printf("Part 2: pseudo-cube on the 3k product points (Theorem 3.5)\n");
    int part2[][4] = {{5, 5, 2, 2}, {5, 5, 3, 2}, {6, 6, 2, 3}};  // k, phi, ell, h
    for (auto& p : part2) {
        Case C(p[0], p[1], p[2]);
        if (!C.N) return 1;
        long long r = C.productCheck();
        int d = C.ds();
        printf("  k = %d, phi = %d, ell = %d (h = %d): |R| = %lld, so F (x) F DS-shatters %d points; DS(F) = %d\n", p[0], p[1],
               p[2], p[3], r, 3 * p[0], d);
        if (r <= 0 || d > p[0] + p[1] - 1) return 1;
    }
    printf("all checks passed\n");
    return 0;
}
