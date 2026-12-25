// Table 1 of the paper and a second check of the small cases of Theorem 1.1.
//
//   g++ -O2 -std=c++20 -o fringe_table scripts/fringe_table.cpp
//   ./fringe_table [R]          (R = 34 by default, at most 40)
//
// Part 1 computes G(r) for r = 1, ..., R: the largest fringe value
//   F(P, Q) = 2 |N \ (X+Y)| - |N \ (X+X)| - |N \ (Y+Y)|,   X = N \ P,  Y = N \ Q,
// over P, Q contained in [1, r-1] with |P| + |Q| <= r, together with the number of ordered
// pairs (P, Q) that attain it, and the pairs themselves when there are at most four. It stops
// with an error if a value differs from Table 1 of the paper (r <= 34) or if the pairs for
// r = 7, 8, 13, 19, 22, 25, 28, 31, 34 differ from those named in the paper. Every
// missing sum lies in P or Q (Lemma 2.2), so only the sums
// s <= r-1 matter, and whether s is a sum depends only on the elements up to s. A depth-first
// search therefore decides for s = 1, 2, ..., r-1 whether s lies in P and in Q and adds the
// contribution of the sum s at once. A later missing sum t of X+Y adds 2, lies in P and in Q,
// and is not yet a sum of the elements decided so far; this bounds what the remaining
// positions can add.
//
// Part 2 checks by brute force that no subset of [0, n-1] that misses at most 6 elements is
// sum-dominant for 16 <= n <= 23. It counts the sum-dominant subsets that miss exactly 7
// elements for 16 <= n <= 30 and checks that for n >= 19 they are the four sets of Corollary 3.2.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <utility>
#include <vector>

using u64 = std::uint64_t;

namespace part1 {
int r, best;
long long pairs;
std::vector<std::pair<u64, u64>> attaining;  // up to four pairs (P, Q) with P >= Q that attain best

// Positions 0, ..., s-1 are decided. x, y are the masks of X and Y on [0, s-1]; xx, yy, xy are
// the masks of X+X, Y+Y and X+Y on [0, r-1] from those positions. `same` says P and Q agree so
// far; the search keeps P >= Q at the first difference and counts the swapped pair as well.
void search(int s, int used, int value, u64 x, u64 y, u64 xx, u64 yy, u64 xy, bool same) {
    if (s == r) {
        if (value > best) best = value, pairs = 0, attaining.clear();
        if (value == best) {
            pairs += same ? 1 : 2;
            if (attaining.size() < 4) attaining.push_back({~x & ((u64(1) << r) - 1), ~y & ((u64(1) << r) - 1)});
        }
        return;
    }
    int room = r - used;
    u64 keep = (u64(1) << r) - 1, bit = u64(1) << s;
    int open = std::popcount(~xy & keep & ~(bit - 1));  // sums t in [s, r-1] not yet in X+Y
    if (value + 2 * std::min(open, room / 2) < best) return;
    for (int inP = 0; inP <= 1; ++inP)
        for (int inQ = 0; inQ <= 1; ++inQ) {
            if (inP + inQ > room || (same && inQ > inP)) continue;
            u64 nx = inP ? x : x | bit, ny = inQ ? y : y | bit;
            u64 nxx = xx, nyy = yy, nxy = xy;
            if (!inP) nxx |= (nx << s) & keep, nxy |= (ny << s) & keep;
            if (!inQ) nyy |= (ny << s) & keep, nxy |= (nx << s) & keep;
            int v = value + 2 * !(nxy & bit) - !(nxx & bit) - !(nyy & bit);
            search(s + 1, used + inP + inQ, v, nx, ny, nxx, nyy, nxy, same && inP == inQ);
        }
}
}  // namespace part1

static int excess(u64 a) {  // |A+A| - |A-A| for a set A of integers in [0, 31]
    u64 s = 0, d = 0, rest = a;
    while (rest) {
        int x = std::countr_zero(rest);
        rest &= rest - 1;
        s |= a << x;
        d |= (a << 31) >> x;
    }
    return std::popcount(s) - std::popcount(d);
}

// Calls f(mask) for every set obtained from [0, n-1] by removing exactly k elements.
template <class F>
static void for_each_removal(int n, int k, F f) {
    std::vector<int> c(k);
    for (int i = 0; i < k; ++i) c[i] = i;
    u64 full = (u64(1) << n) - 1;
    while (true) {
        u64 m = full;
        for (int x : c) m ^= u64(1) << x;
        f(m);
        int i = k - 1;
        while (i >= 0 && c[i] == n - k + i) --i;
        if (i < 0) return;
        ++c[i];
        for (int j = i + 1; j < k; ++j) c[j] = c[j - 1] + 1;
    }
}

static std::string show(u64 m) {  // the set {i : bit i of m is set}
    std::string t = "{";
    for (int i = 0; i < 64; ++i)
        if (m >> i & 1) t += (t.size() > 1 ? "," : "") + std::to_string(i);
    return t + "}";
}

static u64 bits(std::vector<int> elements) {
    u64 m = 0;
    for (int x : elements) m |= u64(1) << x;
    return m;
}

static std::pair<u64, u64> family_b(int k) {  // P_k and Q_k of Proposition 5.1(b)
    std::vector<int> p = {1}, q;
    for (int j = 0; j < k; ++j) {
        for (int t : {4, 5, 6}) p.push_back(5 * j + t);
        for (int t : {3, 4, 6}) q.push_back(5 * j + t);
    }
    return {bits(p), bits(q)};
}

static std::pair<u64, u64> family_c(int k) {  // P'_k and Q'_k of Proposition 5.1(c)
    std::vector<int> p = {2, 4}, q = {3, 4};
    for (int j = 0; j < k; ++j) {
        for (int t : {7, 8, 9}) p.push_back(5 * j + t);
        for (int t : {6, 8, 9}) q.push_back(5 * j + t);
    }
    return {bits(p), bits(q)};
}

// The pairs (P, Q) attaining G(r) that the paper names, one of each pair and its swap.
static std::vector<std::pair<u64, u64>> named_pairs(int r) {
    if (r == 7) return {{bits({3, 5, 6}), bits({2, 4, 5, 6})}, {bits({3, 4, 6}), bits({1, 4, 5, 6})}};
    if (r == 8) return {{bits({3, 4, 6, 7}), bits({2, 5, 6, 7})}};
    if (r == 13 || r == 19 || r == 25 || r == 31) return {family_b((r - 1) / 6)};
    if (r == 22 || r == 28) return {family_c((r - 4) / 6)};
    if (r == 34) {
        std::vector<int> p = {2, 5, 6, 7, 8, 11}, q;
        for (int t = 14; t <= 25; ++t) p.push_back(t);
        for (int j = 1; j <= 8; ++j) q.push_back(3 * j), q.push_back(3 * j + 1);
        return {family_c(5), {bits(p), bits(q)}};
    }
    return {};
}

static bool same_pairs(std::vector<std::pair<u64, u64>> found, std::vector<std::pair<u64, u64>> named) {
    if (found.size() != named.size()) return false;
    for (auto [p, q] : named) {
        bool seen = false;
        for (auto [a, b] : found) seen = seen || (a == p && b == q) || (a == q && b == p);
        if (!seen) return false;
    }
    return true;
}

static u64 without(int n, std::vector<int> removed) {
    u64 m = (u64(1) << n) - 1;
    for (int x : removed) m ^= u64(1) << x;
    return m;
}

int main(int argc, char** argv) {
    int rmax = argc > 1 ? std::atoi(argv[1]) : 34;
    if (rmax < 1 || rmax > 40) {
        std::fprintf(stderr, "R must lie in [1, 40]\n");
        return 1;
    }

    // Table 1 of the paper: G(r) and the number of ordered pairs attaining it, r = 1, ..., 34.
    const int table_g[] = {0, 0, 0, 0, 0, 0, 0, 1, 2, 2, 2, 2, 2, 3, 3, 3, 4, 4,
                           4, 5, 5, 5, 6, 6, 6, 7, 7, 7, 8, 8, 8, 9, 9, 9, 10};
    const long long table_pairs[] = {1, 1, 2, 7, 15, 57, 158, 4, 2, 6, 24, 88, 316, 2, 6, 32, 12, 78,
                                     390, 2, 10, 44, 2, 14, 92, 2, 14, 74, 2, 22, 172, 2, 18, 112, 4};
    std::printf("  r  G(r)  ordered pairs attaining G(r)\n");
    std::vector<int> table(rmax + 1);
    part1::best = 0;  // G is nondecreasing, so G(r-1) is a lower bound for G(r)
    for (int r = 1; r <= rmax; ++r) {
        part1::r = r;
        part1::pairs = 0;
        part1::attaining.clear();
        part1::search(1, 0, 0, 1, 1, 1, 1, 1, true);  // 0 lies in X and Y, and 0 = 0 + 0
        table[r] = part1::best;
        std::printf("%3d %5d  %lld", r, part1::best, part1::pairs);
        if (part1::best > 0 && part1::pairs <= 4)
            for (auto [p, q] : part1::attaining) {
                std::printf("  (%s, %s)", show(p).c_str(), show(q).c_str());
                if (p != q) std::printf(" and its swap");
            }
        std::printf("\n");
        std::fflush(stdout);
        if (r <= 34 && (part1::best != table_g[r] || part1::pairs != table_pairs[r])) {
            std::printf("r = %d differs from Table 1\n", r);
            return 1;
        }
        auto named = named_pairs(r);
        if (!named.empty() && !same_pairs(part1::attaining, named)) {
            std::printf("r = %d: the attaining pairs differ from the paper\n", r);
            return 1;
        }
    }
    std::printf("least r with G(r) >= c:");
    for (int c = 1; c <= table[rmax]; ++c) {
        int r = 1;
        while (table[r] < c) ++r;
        std::printf("  c=%d: %d", c, r);
    }
    std::printf("\n");

    for (int n = 16; n <= 23; ++n) {
        long long found = 0;
        for (int k = 0; k <= 6; ++k)
            for_each_removal(n, k, [&](u64 m) { found += excess(m) > 0; });
        if (found) {
            std::printf("n = %d: %lld sum-dominant sets miss at most 6 elements\n", n, found);
            return 1;
        }
    }
    std::printf("16 <= n <= 23: no sum-dominant set misses at most 6 elements\n");

    std::printf("sum-dominant sets missing exactly 7 elements, n = 16, ..., 30:");
    for (int n = 16; n <= 30; ++n) {
        std::vector<u64> four = {
            without(n, {3, 5, 6, n - 7, n - 6, n - 5, n - 3}), without(n, {2, 4, 5, 6, n - 7, n - 6, n - 4}),
            without(n, {3, 4, 6, n - 7, n - 6, n - 5, n - 2}), without(n, {1, 4, 5, 6, n - 7, n - 5, n - 4})};
        long long found = 0;
        bool others = false;
        for_each_removal(n, 7, [&](u64 m) {
            if (excess(m) <= 0) return;
            ++found;
            if (m != four[0] && m != four[1] && m != four[2] && m != four[3]) others = true;
        });
        if (n >= 19 && (found != 4 || others)) {
            std::printf("\nn = %d: not the four sets of Corollary 3.2\n", n);
            return 1;
        }
        if (n <= 18 && found != std::vector<long long>{6, 10, 8}[n - 16]) {
            std::printf("\nn = %d: %lld sets, not the number in the paper\n", n, found);
            return 1;
        }
        std::printf(" %lld", found);
    }
    std::printf("\nfor 19 <= n <= 30 they are the four sets of Corollary 3.2\n");
    return 0;
}
