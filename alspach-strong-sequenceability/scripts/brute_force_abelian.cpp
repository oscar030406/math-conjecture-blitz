// Direct check of Theorem A: every abelian group of order at most 32 is strongly sequenceable.
// For each group G = Z/d1 x ... x Z/dr with d1 | d2 | ... | dr and order n <= 32, the program
// searches every subset A of G \ {0} for a sequencing. A separate routine checks every
// ordering it finds against the definition. The program uses no symmetry and no certificate.
//
// Build and run (C++17):
//   g++ -std=c++17 -O2 -march=native scripts/brute_force_abelian.cpp -o brute-force
//   ./brute-force                  the 55 groups of order 1 to 32, all hardware threads
//   ./brute-force 22 32            the groups of order 22 to 32
//   ./brute-force --group 2,4,4    one group, given by its invariant factors
//   ./brute-force --list           the invariant factors of all groups of order at most 32
//   ./brute-force --count 8 12 9   for the groups of order 8 to 12, the number of sequencings
//                                  of each subset with at most 9 elements
// The option --threads N sets the number of threads.
#include <algorithm>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <mutex>
#include <string>
#include <thread>
#include <vector>

// An element with coordinates (c1, ..., cr), 0 <= ci < di, is the integer
// c1 + d1*(c2 + d2*(c3 + ...)). A set of elements is a 32-bit mask.
struct Group {
    int n = 1, r = 0;
    int d[5] = {0};
    int coord[32][5] = {{0}};
    uint8_t add[32][32] = {{0}};
    uint8_t neg[32] = {0};
    uint32_t minus[32][4][256] = {{{0}}};  // minus[p][j][b] = {u - p : u in the mask b << 8j}
    std::string name;
};

static int encode(const Group& g, const int* c) {
    int x = 0;
    for (int i = g.r - 1; i >= 0; --i) x = x * g.d[i] + c[i];
    return x;
}

static Group make_group(const std::vector<int>& factors) {
    Group g;
    g.r = (int)factors.size();
    for (int i = 0; i < g.r; ++i) {
        g.d[i] = factors[i];
        g.n *= factors[i];
        g.name += (i ? "xZ" : "Z") + std::to_string(factors[i]);
    }
    if (g.r == 0) g.name = "Z1";
    for (int x = 0; x < g.n; ++x) {
        int y = x;
        for (int i = 0; i < g.r; ++i) {
            g.coord[x][i] = y % g.d[i];
            y /= g.d[i];
        }
    }
    for (int x = 0; x < g.n; ++x) {
        int c[5];
        for (int y = 0; y < g.n; ++y) {
            for (int i = 0; i < g.r; ++i) c[i] = (g.coord[x][i] + g.coord[y][i]) % g.d[i];
            g.add[x][y] = (uint8_t)encode(g, c);
        }
        for (int i = 0; i < g.r; ++i) c[i] = (g.d[i] - g.coord[x][i]) % g.d[i];
        g.neg[x] = (uint8_t)encode(g, c);
    }
    for (int p = 0; p < g.n; ++p)
        for (int j = 0; j < 4; ++j)
            for (int b = 0; b < 256; ++b) {
                uint32_t m = 0;
                for (int t = 0; t < 8; ++t) {
                    int u = 8 * j + t;
                    if ((b >> t & 1) && u < g.n) m |= 1u << g.add[u][g.neg[p]];
                }
                g.minus[p][j][b] = m;
            }
    // Self-test of the tables that the search uses: coordinates are a bijection,
    // x + (-x) = 0, and minus[p] sends each element u to the solution w of w + p = u.
    for (int x = 0; x < g.n; ++x) {
        bool ok = encode(g, g.coord[x]) == x && g.add[x][g.neg[x]] == 0;
        for (int p = 0; p < g.n; ++p) {
            uint32_t m = g.minus[p][x >> 3][1u << (x & 7)];
            ok = ok && __builtin_popcount(m) == 1 && g.add[__builtin_ctz(m)][p] == x;
        }
        if (!ok) {
            std::fprintf(stderr, "table self-test failed in %s at element %d\n", g.name.c_str(), x);
            std::exit(4);
        }
    }
    return g;
}

// All groups of order n, as chains d1 | d2 | ... | dr with d1 >= 2 and product n.
static void chains(int n, int prev, std::vector<int>& chain, std::vector<std::vector<int>>& out) {
    if (n == 1) { out.push_back(chain); return; }
    for (int d = prev; d <= n; d += prev)
        if (d >= 2 && n % d == 0) {
            chain.push_back(d);
            chains(n / d, d, chain, out);
            chain.pop_back();
        }
}

static std::vector<std::vector<int>> groups_of_order(int n) {
    std::vector<std::vector<int>> out;
    std::vector<int> chain;
    chains(n, 1, chain, out);
    return out;
}

static inline uint32_t translate_minus(const Group& g, uint32_t m, unsigned p) {
    const uint32_t (*t)[256] = g.minus[p];
    return t[0][m & 255] | t[1][(m >> 8) & 255] | t[2][(m >> 16) & 255] | t[3][m >> 24];
}

struct Search {
    const Group* g = nullptr;
    uint64_t nodes = 0, budget = 0;
    unsigned rot = 0;  // rotation of the candidate order; retries use other rotations
    int order[32];
    bool aborted = false;

    // remaining: elements not yet placed; p: current partial sum;
    // used: partial sums that later partial sums must avoid (0, s and all earlier ones).
    bool dfs(uint32_t remaining, unsigned p, uint32_t used, int depth) {
        if (__builtin_popcount(remaining) <= 1) {  // the last element brings the sum to s
            if (remaining) order[depth] = __builtin_ctz(remaining);
            return true;
        }
        if (++nodes > budget) { aborted = true; return false; }
        uint32_t allowed = remaining & ~translate_minus(*g, used, p);  // a with p + a not used
        uint32_t rotated = rot ? ((allowed >> rot) | (allowed << (32 - rot))) : allowed;
        while (rotated) {
            unsigned bit = __builtin_ctz(rotated);
            rotated &= rotated - 1;
            unsigned a = (bit + rot) & 31;
            unsigned q = g->add[p][a];
            order[depth] = (int)a;
            if (dfs(remaining & ~(1u << a), q, used | (1u << q), depth + 1)) return true;
            if (aborted) return false;
        }
        return false;
    }
};

// The same search without a budget: the number of sequencings of the remaining elements.
static uint64_t count_dfs(const Group& g, uint32_t remaining, unsigned p, uint32_t used) {
    if (__builtin_popcount(remaining) <= 1) return 1;
    uint64_t total = 0;
    for (uint32_t allowed = remaining & ~translate_minus(g, used, p); allowed; allowed &= allowed - 1) {
        unsigned a = __builtin_ctz(allowed), q = g.add[p][a];
        total += count_dfs(g, remaining & ~(1u << a), q, used | (1u << q));
    }
    return total;
}

// Definition check, independent of the search and of its tables: the ordering lists each
// element of S once, the partial sums p_1..p_k are pairwise distinct, and p_1..p_{k-1}
// are nonzero. The partial sums are computed coordinate by coordinate.
static bool is_sequencing(const Group& g, uint32_t S, const int* order, int k) {
    uint32_t listed = 0, seen = 0;
    int c[5] = {0};
    for (int i = 0; i < k; ++i) {
        int a = order[i];
        if (a <= 0 || a >= g.n || !(S >> a & 1u) || (listed >> a & 1u)) return false;
        listed |= 1u << a;
        for (int j = 0; j < g.r; ++j) c[j] = (c[j] + g.coord[a][j]) % g.d[j];
        int p = encode(g, c);
        if (seen >> p & 1u) return false;
        if (i < k - 1 && p == 0) return false;
        seen |= 1u << p;
    }
    return listed == S;
}

static unsigned sum_of(const Group& g, uint32_t S) {
    unsigned s = 0;
    for (uint32_t rest = S; rest; rest &= rest - 1) s = g.add[s][__builtin_ctz(rest)];
    return s;
}

struct Result {
    uint64_t sequenced[33] = {0}, nodes = 0, max_nodes = 0, retried = 0, hard21 = 0, hard_ge21 = 0;
    uint64_t mask_sum = 0;  // the sum of the masks of all treated subsets
    std::vector<uint32_t> failures;
    double seconds = 0;
};

static Result run_group(const Group& g, int threads) {
    Result res;
    const uint64_t total = 1ull << (g.n - 1);
    const uint64_t chunk = std::max<uint64_t>(1, std::min<uint64_t>(1ull << 16, total >> 10));
    std::atomic<uint64_t> next(0);
    std::mutex mu;
    auto t0 = std::chrono::steady_clock::now();
    auto worker = [&]() {
        Result local;
        Search search;
        search.g = &g;
        for (;;) {
            uint64_t start = next.fetch_add(chunk);
            if (start >= total) break;
            uint64_t stop = std::min(start + chunk, total);
            for (uint64_t index = start; index < stop; ++index) {
                uint32_t S = (uint32_t)(index << 1);  // subsets of the nonzero elements 1..n-1
                int k = __builtin_popcount(S);
                unsigned s = sum_of(g, S);
                local.mask_sum += S;
                // Sets that Corollary 6.1 does not reduce: s != 0 and -s in A.
                if (s != 0 && (S >> g.neg[s] & 1u)) {
                    if (k == 21) ++local.hard21;
                    if (k >= 21) ++local.hard_ge21;
                }
                bool found = false;
                uint64_t budget = 20000, spent = 0;
                for (int attempt = 0; attempt < 40 && !found; ++attempt) {
                    search.nodes = 0;
                    search.budget = budget;
                    search.aborted = false;
                    search.rot = (unsigned)((attempt * 7 + (index & 31)) & 31);
                    found = search.dfs(S, 0, (1u << 0) | (1u << s), 0);
                    spent += search.nodes;
                    if (attempt == 1) ++local.retried;
                    if (!found) {
                        if (!search.aborted) break;  // the search space is exhausted
                        budget *= 2;
                    }
                }
                local.nodes += spent;
                local.max_nodes = std::max(local.max_nodes, spent);
                if (found && !is_sequencing(g, S, search.order, k)) {
                    std::lock_guard<std::mutex> lock(mu);
                    std::fprintf(stderr, "definition check failed in %s for the subset mask %#x\n",
                                 g.name.c_str(), S);
                    std::exit(2);
                }
                if (found) ++local.sequenced[k]; else local.failures.push_back(S);
            }
        }
        std::lock_guard<std::mutex> lock(mu);
        for (int k = 0; k <= 32; ++k) res.sequenced[k] += local.sequenced[k];
        res.nodes += local.nodes;
        res.max_nodes = std::max(res.max_nodes, local.max_nodes);
        res.retried += local.retried;
        res.mask_sum += local.mask_sum;
        res.hard21 += local.hard21;
        res.hard_ge21 += local.hard_ge21;
        res.failures.insert(res.failures.end(), local.failures.begin(), local.failures.end());
    };
    std::vector<std::thread> pool;
    for (int i = 0; i < threads; ++i) pool.emplace_back(worker);
    for (auto& thread : pool) thread.join();
    res.seconds = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    return res;
}

static std::vector<int> parse_factors(const char* text) {
    std::vector<int> factors;
    for (const char* p = text; *p;) {
        factors.push_back(std::atoi(p));
        while (*p && *p != ',') ++p;
        if (*p == ',') ++p;
    }
    return factors;
}

static std::string join(const std::vector<int>& factors) {
    std::string out;
    for (size_t i = 0; i < factors.size(); ++i) out += (i ? "," : "") + std::to_string(factors[i]);
    return out.empty() ? "1" : out;
}

int main(int argc, char** argv) {
    int threads = (int)std::thread::hardware_concurrency();
    std::vector<const char*> args;
    for (int i = 1; i < argc; ++i) {
        if (!std::strcmp(argv[i], "--threads") && i + 1 < argc) threads = std::atoi(argv[++i]);
        else args.push_back(argv[i]);
    }
    if (threads < 1) threads = 1;

    if (!args.empty() && !std::strcmp(args[0], "--list")) {
        for (int n = 1; n <= 32; ++n)
            for (const auto& f : groups_of_order(n)) std::printf("%s\n", join(f).c_str());
        return 0;
    }

    if (!args.empty() && !std::strcmp(args[0], "--count")) {
        if (args.size() != 4) { std::fprintf(stderr, "usage: --count MIN MAX MAXSIZE\n"); return 1; }
        int lo = std::atoi(args[1]), hi = std::atoi(args[2]), max_size = std::atoi(args[3]);
        for (int n = lo; n <= hi; ++n)
            for (const auto& f : groups_of_order(n)) {
                Group g = make_group(f);
                for (uint64_t index = 0; index < (1ull << (n - 1)); ++index) {
                    uint32_t S = (uint32_t)(index << 1);
                    int k = __builtin_popcount(S);
                    if (k > max_size) continue;
                    uint64_t by_search = count_dfs(g, S, 0, (1u << 0) | (1u << sum_of(g, S)));
                    // Second count: all k! orderings, each tested by the definition check.
                    int order[32], m = 0;
                    for (uint32_t rest = S; rest; rest &= rest - 1) order[m++] = __builtin_ctz(rest);
                    uint64_t by_definition = 0;
                    do by_definition += is_sequencing(g, S, order, k);
                    while (std::next_permutation(order, order + k));
                    if (by_search != by_definition) {
                        std::fprintf(stderr, "count mismatch in %s for %#x: %llu and %llu\n", g.name.c_str(),
                                     S, (unsigned long long)by_search, (unsigned long long)by_definition);
                        return 3;
                    }
                    std::printf("%s %u %llu\n", join(f).c_str(), S, (unsigned long long)by_search);
                }
            }
        return 0;
    }

    std::vector<std::vector<int>> selected;
    bool everything = false;
    if (args.size() == 2 && !std::strcmp(args[0], "--group")) {
        selected.push_back(parse_factors(args[1]));
    } else {
        int lo = args.size() > 0 ? std::atoi(args[0]) : 1, hi = args.size() > 1 ? std::atoi(args[1]) : 32;
        everything = lo == 1 && hi == 32;
        for (int n = lo; n <= hi; ++n)
            for (const auto& f : groups_of_order(n)) selected.push_back(f);
    }

    uint64_t binom[33][33] = {{0}};
    for (int a = 0; a <= 32; ++a) {
        binom[a][0] = 1;
        for (int b = 1; b <= a; ++b) binom[a][b] = binom[a - 1][b - 1] + binom[a - 1][b];
    }
    bool all_ok = true;
    uint64_t subsets = 0;
    double seconds = 0;
    for (const auto& f : selected) {
        Group g = make_group(f);
        if (g.n > 32) { std::fprintf(stderr, "order %d exceeds 32\n", g.n); return 1; }
        Result res = run_group(g, threads);
        uint64_t sequenced = 0;
        // Each nonzero element lies in 2^(n-2) subsets, so the masks add up to 2^(n-2) (2^n - 2).
        // A subset treated twice and another one missed change this sum.
        uint64_t mask_sum = g.n == 1 ? 0 : (1ull << (g.n - 2)) * ((1ull << g.n) - 2);
        bool ok = res.failures.empty() && res.mask_sum == mask_sum;
        for (int k = 0; k < g.n; ++k) {
            sequenced += res.sequenced[k];
            ok = ok && res.sequenced[k] == binom[g.n - 1][k];
        }
        all_ok = all_ok && ok;
        subsets += sequenced;
        seconds += res.seconds;
        std::printf("%-12s n=%2d subsets=%llu sequenced=%llu failures=%zu retried=%llu max_nodes=%llu "
                    "nodes=%llu hard21=%llu hard21+=%llu seconds=%.1f %s\n",
                    g.name.c_str(), g.n, (unsigned long long)(1ull << (g.n - 1)), (unsigned long long)sequenced,
                    res.failures.size(), (unsigned long long)res.retried, (unsigned long long)res.max_nodes,
                    (unsigned long long)res.nodes, (unsigned long long)res.hard21,
                    (unsigned long long)res.hard_ge21, res.seconds, ok ? "ok" : "FAILED");
        for (uint32_t S : res.failures) std::printf("FAIL %s %#x\n", g.name.c_str(), S);
        std::fflush(stdout);
    }
    std::printf("groups=%zu subsets=%llu seconds=%.1f threads=%d\n", selected.size(),
                (unsigned long long)subsets, seconds, threads);
    if (all_ok && everything && selected.size() == 55)
        std::printf("PASS: all 55 abelian groups of order at most 32 are strongly sequenceable.\n");
    return all_ok ? 0 : 1;
}
