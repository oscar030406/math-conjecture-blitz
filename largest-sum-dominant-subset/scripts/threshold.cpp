// For c = FIRST, ..., LAST look for pairs P, Q with |P| + |Q| <= 3c+3 and F(P, Q) >= c.
// If there are none, then r_c = 3c+4 by Proposition 5.1. The proof of Proposition 5.4 in the paper
// describes the search and its rules (1)-(4).
//
//   g++ -O3 -std=c++20 -mpopcnt -mlzcnt -mbmi -mbmi2 -fopenmp -o threshold threshold.cpp
//   ./threshold [LAST [FIRST [EXTRA]]]
//
// The search for c uses the lower bounds for smaller c, so a proof needs FIRST = 3. EXTRA = 1 allows
// |P| + |Q| = 3c+4 and counts the pairs that attain r_c.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <omp.h>

using Word = std::uint64_t;
using Wide = unsigned __int128;

// Sets of integers in [0, 63] or [0, 127] are bit masks.
static int size(Word a) { return std::popcount(a); }
static int size(Wide a) { return size(Word(a)) + size(Word(a >> 64)); }
static int least(Word a) { return std::countr_zero(a); }
static int least(Wide a) { return Word(a) ? least(Word(a)) : 64 + least(Word(a >> 64)); }
static int greatest(Word a) { return 63 - std::countl_zero(a); }
static int greatest(Wide a) { return a >> 64 ? 64 + greatest(Word(a >> 64)) : greatest(Word(a)); }
static Word flip(Word a) {
    a = (a & 0x5555555555555555) << 1 | (a >> 1 & 0x5555555555555555);
    a = (a & 0x3333333333333333) << 2 | (a >> 2 & 0x3333333333333333);
    a = (a & 0x0f0f0f0f0f0f0f0f) << 4 | (a >> 4 & 0x0f0f0f0f0f0f0f0f);
    return __builtin_bswap64(a);
}
static Wide flip(Wide a) { return Wide(flip(Word(a))) << 64 | flip(Word(a >> 64)); }

// The score F_j and the cost C_j of a pair count only the elements of P and Q in [1, j].
// An entry [j][s] with s >= 0 is a bound for the cost C_j of a pair with score F_j >= s.
using Table = std::array<std::array<std::int8_t, 32>, 96>;
static Table filled(int value) {
    Table table;
    for (auto &row : table) row.fill(std::int8_t(value));
    return table;
}

template <class Mask>
struct Search {
    static constexpr int bits = 8 * sizeof(Mask);
    static constexpr auto identity = [] {
        std::array<std::int8_t, bits> a{};
        for (int j = 0; j < bits; ++j) a[j] = std::int8_t(j);
        return a;
    }();
    static Mask one(int j) { return Mask(1) << j; }
    static Mask below(int j) { return one(j) - 1; }
    // The set t - a for a subset a of [0, t].
    static Mask reflect(Mask a, int t) { return flip(a) >> (bits - 1 - t); }

    // The integers below i are decided. X and Y contain those that lie outside P and outside Q,
    // XX and YY are the sums X+X and Y+Y, and open contains every z >= i that can still be missing
    // from X+Y. No pair with this prefix has j missing from X+Y, score F_j >= s and cost
    // C_j <= refuted[j][s].
    struct Prefix {
        Mask X, Y, XX, YY, open;
        int i, cost, score;
        Table refuted;
    };

    const int c, budget, lowest, highest;
    unsigned long long prefixes = 0, pairs = 0;

    // The bound kappa(s) for the cost of a score s < c.
    static int required(int s) { return s <= 0 ? 0 : s <= 2 ? s + 6 : 3 * s + 4; }

    // The test T(t, s, b). It returns false if it finds a contradiction. Z contains the integers
    // missing from X+Y that are chosen so far, in decreasing order from t. A and B are the sets X*
    // and Y* of the integers in [0, t] that are not known to lie in P and in Q.
    // The suffix r marks a reflected set, for example Ar = t - A.
    struct Test {
        const Search &search;
        Prefix &p;
        Table &passed;
        const int t, s, b;
        int steps;
        const Mask Xr = reflect(p.X, t), Yr = reflect(p.Y, t), late = below(t + 1 - p.i);
        const Mask newx = ~reflect(p.XX & below(t + 1), t) & late;
        const Mask newy = ~reflect(p.YY & below(t + 1), t) & late;

        // Rule (2): decide whether |P*| + |Q*| + |M| <= b for a largest set M of disjoint pairs (x, y)
        // with x in A, y in B and x + y in Z. If x + y = t - d, then t - y = x + d lies in Br, and
        // the pair is stored as (x, x + d).
        bool affordable(Mask A, Mask Br, Mask Zr) const {
            // The sum exceeds b if M has at least this number of elements.
            int need = b + 1 - 2 * (t + 1) + size(A) + size(Br);
            if (std::min(size(A), size(Br)) < need) return true;
            // For each d in turn put all pairs into M that are disjoint from the earlier ones.
            Mask freex = A, freey = Br;
            std::array<Mask, bits> chosen;
            int count = 0;
            for (Mask z = Zr; z; z &= z - 1) {
                Mask pairs = chosen[count++] = freex & freey >> least(z);
                if ((need -= size(pairs)) <= 0) return false;
                freex ^= pairs;
                freey ^= pairs << least(z);
            }
            // The partner of x + d is x. For d = 0 this is the identity.
            auto partner = identity;
            count = 1;
            for (Mask z = Zr & (Zr - 1); z; z &= z - 1)
                for (Mask pairs = chosen[count++]; pairs; pairs &= pairs - 1)
                    partner.at(least(pairs) + least(z)) = std::int8_t(least(pairs));
            // Enlarge M along alternating paths that start in the elements x without a partner.
            Mask unseen = Br;
            auto augment = [&](auto &self, int x) -> bool {
                Mask next = Zr << x & unseen;
                if (Mask ends = next & freey) {
                    freey ^= ends & -ends;
                    partner.at(least(ends)) = std::int8_t(x);
                    return true;
                }
                for (; next; next = Zr << x & unseen) {
                    int y = least(next);
                    unseen ^= one(y);
                    if (self(self, partner.at(y))) {
                        partner.at(y) = std::int8_t(x);
                        return true;
                    }
                }
                return false;
            };
            for (; size(freex) >= need; freex &= freex - 1) {
                Mask before = unseen;
                if (augment(augment, least(freex))) {
                    if (--need == 0) return false;
                    unseen = before;
                }
            }
            return true;
        }

        // Rule (3): the reflections of those candidates that are not sums of two elements of A.
        static Mask lost(Mask A, Mask Ar, Mask candidates) {
            Mask result = 0;
            for (; candidates; candidates &= candidates - 1)
                if (!(A & Ar >> least(candidates))) result |= candidates & -candidates;
            return result;
        }

        // Rule (3): t-d cannot be a sum of two elements of A and also one of two elements of B
        // such that all four mixed sums avoid Z.
        bool conflict(Mask A, Mask Ar, Mask B, Mask Br, Mask Z, Mask Zr, int d) const {
            Mask left = A & Ar >> d, right = B & Br >> d;
            auto shift = [&](int k) { return k >= 0 ? Zr << k : Zr >> -k; };
            for (Mask u = left & below((t - d) / 2 + 1); u; u &= u - 1) {
                int x = least(u), y = t - d - x;
                if (right & ~(Z >> x | Z >> y | shift(x - d) | shift(y - d))) return false;
            }
            return true;
        }

        // Choose the elements of Z after the first k. Return false if every choice fails.
        bool extend(Mask A, Mask Ar, Mask B, Mask Br, Mask Zr, Mask open, int k) {
            Mask lostx = lost(A, Ar, newx & ~Ar), losty = lost(B, Br, newy & ~Br);
            auto missing = [&] { return (s - p.score + size(lostx) + size(losty) + 1) / 2 - k; };
            if (k >= 2 && missing() <= 2) {
                Mask Z = reflect(Zr, t);
                for (Mask v = Zr & ~(lostx | losty); v; v &= v - 1)
                    if (conflict(A, Ar, B, Br, Z, Zr, least(v))) lostx |= v & -v;
            }
            int need = missing();
            if (need <= 0) return true;
            if (size(open) < need) return false;
            if (--steps < 0) return true;
            for (; size(open) >= need; open ^= one(greatest(open))) {
                // Rule (4) for the next element j of Z.
                int j = greatest(open), d = t - j;
                Mask above = below(d);
                int score = s - 2 * k + size(Mask(lostx & above)) + size(Mask(losty & above));
                int cost = b - size(Mask(above & ~Ar)) - size(Mask(above & ~Br));
                if (score >= search.c || cost < required(score)) return false;
                bool nested = score >= 0 && score > p.score;
                if (nested && cost <= p.refuted.at(j).at(score)) continue;
                // Rule (1): j-y lies in P for y in Y, and j-x lies in Q for x in X.
                Mask A1 = A & ~(Yr >> d), A1r = Ar & ~(p.Y << d);
                Mask B1 = B & ~(Xr >> d), B1r = Br & ~(p.X << d);
                if (affordable(A1, B1r, Zr | one(d)) &&
                    (!nested || search.possible(p, passed, j, score, cost, open)) &&
                    extend(A1, A1r, B1, B1r, Zr | one(d), open ^ one(j), k + 1))
                    return true;
            }
            return false;
        }

        bool run(Mask open) {
            Mask all = below(t + 1), past = below(p.i), pastr = all & ~late;
            Mask A = all & ~(past & ~p.X) & ~Yr, Ar = all & ~(pastr & ~Xr) & ~p.Y;
            Mask B = all & ~(past & ~p.Y) & ~Xr, Br = all & ~(pastr & ~Yr) & ~p.X;
            return affordable(A, Br, 1) && extend(A, Ar, B, Br, 1, open & below(t), 1);
        }
    };

    // The test T(j, s, b) inside another test. Its results are kept for the prefix.
    bool possible(Prefix &p, Table &passed, int j, int s, int b, Mask open) const {
        if (b >= passed.at(j).at(s)) return true;
        bool result = Test{*this, p, passed, j, s, b, 100}.run(open);
        (result ? passed : p.refuted).at(j).at(s) = std::int8_t(b);
        return result;
    }

    void visit(Prefix p) {
        if (p.score >= c) {
            // The integer decided last is the largest one missing from X+Y.
            if (p.i > lowest) {
#pragma omp atomic
                pairs += p.X == p.Y ? 1 : 2;
            }
            return;
        }
        int i = p.i, need = (c - p.score + 1) / 2;
        Mask open = p.open & ~below(i);
        auto hopeless = [&] { return size(open) < need || greatest(open) < lowest; };
        if (p.cost + 2 * need > budget || hopeless()) return;
#pragma omp atomic
        ++prefixes;
        if (i >= 8) {
            Table passed = filled(127);
            while (!Test{*this, p, passed, greatest(open), c, budget, 10000}.run(open)) {
                open ^= one(greatest(open));
                if (hopeless()) return;
            }
        }
        for (int choice = 0; choice < 4; ++choice) {
            bool x = !(choice & 1), y = !(choice & 2);
            // Some z >= i is missing from X+Y, so i lies in P and in Q if no other z is left.
            // Swapping P and Q makes one of two choices superfluous as long as they agree.
            if ((greatest(open) == i && (x || y)) || (choice == 2 && p.X == p.Y)) continue;
            Prefix q = p;
            q.i = i + 1;
            q.open = open;
            if (x) q.X |= one(i), q.XX |= q.X << i, q.open &= ~(q.Y << i);
            if (y) q.Y |= one(i), q.YY |= q.Y << i, q.open &= ~(q.X << i);
            q.cost += !x + !y;
            q.score += 2 * !!(q.open & one(i)) - !(q.XX & one(i)) - !(q.YY & one(i));
#pragma omp task firstprivate(q) if (i < 14)
            visit(q);
        }
    }

    void run() {
#pragma omp parallel
#pragma omp single
        visit({1, 1, 1, 1, below(highest + 1) & ~Mask(1), 1, 0, 0, filled(-1)});
    }
};

int main(int argc, char **argv) {
    int last = argc > 1 ? std::atoi(argv[1]) : 18, first = argc > 2 ? std::atoi(argv[2]) : 3;
    int extra = argc > 3 ? std::atoi(argv[3]) : 0;
    if (first < 3 || last < first || last > 29 || extra < 0 || extra > 1) {
        std::fputs("usage: threshold [LAST [FIRST [EXTRA]]] with 3 <= FIRST <= LAST <= 29, EXTRA = 0 or 1\n", stderr);
        return 2;
    }
    for (int c = first; c <= last; ++c) {
        // Search the pairs whose largest integer t missing from X+Y is at most 62, then the others.
        // The cost is at least t+1.
        int budget = 3 * c + 3 + extra;
        double begin = omp_get_wtime();
        Search<Word> small{c, budget, 1, std::min(budget - 1, 62)};
        Search<Wide> large{c, budget, 63, budget - 1};
        small.run();
        if (budget > 63) large.run();
        unsigned long long pairs = small.pairs + large.pairs;
        std::printf("c = %d: %llu pairs with |P|+|Q| <= %d and F(P,Q) >= %d (%llu prefixes, %.1f s)\n",
                    c, pairs, budget, c, small.prefixes + large.prefixes, omp_get_wtime() - begin);
        std::fflush(stdout);
        if (!extra && pairs) return 1;
    }
}
