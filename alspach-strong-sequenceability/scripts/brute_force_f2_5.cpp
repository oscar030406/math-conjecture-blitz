// Second, independent check of Theorem A: every subset of F_2^5 \ {0} has a sequencing.
// It uses no symmetry, no complements and no certificate. It searches each of the
// 2^31 subsets directly and checks every ordering it finds against the definition.
// It also counts the subsets with a nonzero sum s that contains s (Section 3.5).
//
// Build and run (C++17):
//   g++ -std=c++17 -O2 -march=native scripts/brute_force_f2_5.cpp -o brute-force
//   ./brute-force                # all 2^31 subsets, all hardware threads
//   ./brute-force 0 1048576 4    # a smaller range [first, last) with 4 threads
#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <mutex>
#include <thread>
#include <vector>

// Vectors of F_2^5 are the integers 0..31; addition is exclusive or.
// A set of vectors is a 32-bit mask: bit v is set when v is in the set.
static inline uint32_t xor_translate(uint32_t m, unsigned p) {
    // Returns the mask of {v ^ p : v in m}.
    if (p & 1) m = ((m & 0x55555555u) << 1) | ((m >> 1) & 0x55555555u);
    if (p & 2) m = ((m & 0x33333333u) << 2) | ((m >> 2) & 0x33333333u);
    if (p & 4) m = ((m & 0x0F0F0F0Fu) << 4) | ((m >> 4) & 0x0F0F0F0Fu);
    if (p & 8) m = ((m & 0x00FF00FFu) << 8) | ((m >> 8) & 0x00FF00FFu);
    if (p & 16) m = (m << 16) | (m >> 16);
    return m;
}

struct Search {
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
        uint32_t allowed = remaining & ~xor_translate(used, p);  // a with p ^ a not used
        uint32_t rotated = rot ? ((allowed >> rot) | (allowed << (32 - rot))) : allowed;
        while (rotated) {
            unsigned bit = __builtin_ctz(rotated);
            rotated &= rotated - 1;
            unsigned a = (bit + rot) & 31;
            order[depth] = (int)a;
            if (dfs(remaining & ~(1u << a), p ^ a, used | (1u << (p ^ a)), depth + 1)) return true;
            if (aborted) return false;
        }
        return false;
    }
};

// Definition check, independent of the search: the ordering lists each element of S once,
// the partial sums p_1..p_k are pairwise distinct, and p_1..p_{k-1} are nonzero.
static bool is_sequencing(uint32_t S, const int* order, int k) {
    uint32_t listed = 0, seen = 0;
    unsigned p = 0;
    for (int i = 0; i < k; ++i) {
        unsigned a = (unsigned)order[i];
        if (a == 0 || a > 31 || !(S >> a & 1u) || (listed >> a & 1u)) return false;
        listed |= 1u << a;
        p ^= a;
        if (seen >> p & 1u) return false;
        if (i < k - 1 && p == 0) return false;
        seen |= 1u << p;
    }
    return listed == S;
}

int main(int argc, char** argv) {
    uint64_t first = argc > 1 ? strtoull(argv[1], nullptr, 0) : 0;
    uint64_t last = argc > 2 ? strtoull(argv[2], nullptr, 0) : (1ull << 31);
    int threads = argc > 3 ? atoi(argv[3]) : (int)std::thread::hardware_concurrency();
    if (threads < 1) threads = 1;
    const uint64_t chunk = 1ull << 18;
    std::atomic<uint64_t> next(first);
    std::mutex mu;
    uint64_t sequenced[32] = {0}, sum_inside[32] = {0};
    std::vector<uint32_t> failures;

    auto worker = [&]() {
        uint64_t local_seq[32] = {0}, local_inside[32] = {0};
        std::vector<uint32_t> local_fail;
        Search search;
        for (;;) {
            uint64_t start = next.fetch_add(chunk);
            if (start >= last) break;
            uint64_t stop = start + chunk < last ? start + chunk : last;
            for (uint64_t index = start; index < stop; ++index) {
                uint32_t S = (uint32_t)(index << 1);  // subsets of {1, ..., 31}
                int k = __builtin_popcount(S);
                unsigned s = 0;
                for (uint32_t rest = S; rest; rest &= rest - 1) s ^= (unsigned)__builtin_ctz(rest);
                if (s != 0 && (S >> s & 1u)) ++local_inside[k];
                bool found = false;
                uint64_t budget = 20000;
                for (int attempt = 0; attempt < 40 && !found; ++attempt) {
                    search.nodes = 0;
                    search.budget = budget;
                    search.aborted = false;
                    search.rot = (unsigned)((attempt * 7 + (index & 31)) & 31);
                    found = search.dfs(S, 0, (1u << 0) | (1u << s), 0);
                    if (!found) {
                        if (!search.aborted) break;  // the search space is exhausted
                        budget *= 2;
                    }
                }
                if (found && !is_sequencing(S, search.order, k)) {
                    std::lock_guard<std::mutex> lock(mu);
                    std::fprintf(stderr, "definition check failed for the subset mask %#x\n", S);
                    std::exit(2);
                }
                if (found) ++local_seq[k]; else local_fail.push_back(S);
            }
        }
        std::lock_guard<std::mutex> lock(mu);
        for (int k = 0; k < 32; ++k) { sequenced[k] += local_seq[k]; sum_inside[k] += local_inside[k]; }
        failures.insert(failures.end(), local_fail.begin(), local_fail.end());
    };

    std::vector<std::thread> pool;
    for (int i = 0; i < threads; ++i) pool.emplace_back(worker);
    for (auto& thread : pool) thread.join();

    uint64_t total = 0, inside_21 = sum_inside[21], inside_hi = 0;
    for (int k = 0; k < 32; ++k) {
        total += sequenced[k];
        if (k >= 21) inside_hi += sum_inside[k];
        std::printf("k=%2d sequenced=%llu\n", k, (unsigned long long)sequenced[k]);
    }
    std::printf("nonzero sum inside the set: k=21: %llu, 21<=k<=31: %llu\n",
                (unsigned long long)inside_21, (unsigned long long)inside_hi);
    std::printf("range [%llu, %llu): sequenced=%llu failures=%zu\n", (unsigned long long)first,
                (unsigned long long)last, (unsigned long long)total, failures.size());
    for (uint32_t S : failures) std::printf("FAIL %#x\n", S);
    if (failures.empty() && first == 0 && last == (1ull << 31) && total == (1ull << 31))
        std::printf("PASS: all 2147483648 subsets of F_2^5 \\ {0} have a sequencing.\n");
    return failures.empty() ? 0 : 1;
}
