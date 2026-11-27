#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cinttypes>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <string>
#include <thread>
#include <vector>

using Mask = uint64_t;
constexpr int max_order = 40;
using Counts = std::array<uint64_t, max_order>;
using Permutation = std::array<int, max_order>;

static Mask bit(int a) { return Mask{1} << a; }
static int first(Mask mask) { return __builtin_ctzll(mask); }
static int size(Mask mask) { return __builtin_popcountll(mask); }

struct PermutedMasks {
    static constexpr int bytes = (max_order + 7) / 8;
    std::array<std::array<Mask, 256>, bytes> table;

    explicit PermutedMasks(const Permutation& permutation) {
        for (int j = 0; j < bytes; ++j) {
            auto& row = table[j];
            row[0] = 0;
            for (int m = 1; m < 256; ++m)
                row[m] = row[m & (m - 1)] | bit(permutation[8 * j + first(m)]);
        }
    }

    Mask operator()(Mask mask) const {
        Mask result = 0;
        for (int j = 0; j < bytes; ++j) result |= table[j][(mask >> (8 * j)) & 255];
        return result;
    }
};

struct Group {
    int a, b, n;
    Mask elements;
    int add[max_order][max_order];
    int neg[max_order];
    std::vector<PermutedMasks> subtract;

    Group(int a, int b) : a(a), b(b), n(a * b), elements(bit(n) - 1) {
        for (int x = 0; x < n; ++x) {
            neg[x] = (a - x % a) % a + a * ((b - x / a) % b);
            for (int y = 0; y < n; ++y)
                add[x][y] = (x % a + y % a) % a + a * ((x / a + y / a) % b);
        }
        if (a > 1) {
            for (int x = 0; x < n; ++x) {
                Permutation translation{};
                for (int y = 0; y < n; ++y) translation[y] = add[neg[x]][y];
                subtract.emplace_back(translation);
            }
        }
    }

    std::string name() const {
        if (a == 1) return "C" + std::to_string(b);
        return "C" + std::to_string(a) + "xC" + std::to_string(b);
    }

    std::vector<Permutation> automorphisms() const {
        int multiples[max_order][max_order + 1];
        for (int x = 0; x < n; ++x) {
            multiples[x][0] = 0;
            for (int k = 1; k <= b; ++k) multiples[x][k] = add[multiples[x][k - 1]][x];
        }

        // The images of the two generators give a homomorphism if a*x = b*y = 0.
        // Omit the identity, which the orbit and stabilizer computations include separately.
        std::vector<Permutation> result;
        for (int x = 0; x < n; ++x) {
            if (multiples[x][a] != 0) continue;
            for (int y = 0; y < n; ++y) {
                if (multiples[y][b] != 0 || (x == 1 % a && y == a)) continue;
                Permutation image{};
                Mask reached = 0;
                for (int z = 0; z < n; ++z) {
                    image[z] = add[multiples[x][z % a]][multiples[y][z / a]];
                    reached |= bit(image[z]);
                }
                if (reached == elements) result.push_back(image);
            }
        }
        return result;
    }
};

template <bool cyclic>
struct Search {
    const Group& group;
    int start;
    int budget;
    bool exhausted;
    std::array<int, max_order> order;

    bool dfs(Mask remaining, int p, Mask used, int depth) {
        if ((remaining & (remaining - 1)) == 0) {
            if (remaining) order[depth] = first(remaining);
            return true;
        }
        if (--budget < 0) {
            exhausted = true;
            return false;
        }

        // Translate the forbidden sums by -p to obtain forbidden next elements.
        Mask forbidden;
        if constexpr (cyclic)
            forbidden = ((used >> p) | (used << (group.n - p))) & group.elements;
        else
            forbidden = group.subtract[p](used);
        Mask allowed = remaining & ~forbidden;
        while (allowed) {
            const Mask upper = allowed >> start;
            const int a = upper ? first(upper) + start : first(allowed);
            allowed ^= bit(a);
            const int q = group.add[p][a];
            order[depth] = a;
            if (dfs(remaining ^ bit(a), q, used | bit(q), depth + 1)) return true;
            if (exhausted) return false;
        }
        return false;
    }

    bool valid(Mask subset, int k) const {
        Mask seen = 0;
        int p0 = 0, p1 = 0;
        for (int i = 0; i < k; ++i) {
            const int a = order[i];
            if (a < 1 || a >= group.n || !(subset & bit(a))) return false;
            subset ^= bit(a);
            if constexpr (cyclic) {
                p1 = (p1 + a) % group.n;
            } else {
                p0 = (p0 + a % group.a) % group.a;
                p1 = (p1 + a / group.a) % group.b;
            }
            const int sum = p0 + group.a * p1;
            if ((seen & bit(sum)) || (sum == 0 && i + 1 < k)) return false;
            seen |= bit(sum);
        }
        return subset == 0;
    }
};

struct HalfSubset {
    Mask mask;
    int sum;
};

static std::vector<HalfSubset> subsets(int begin, int end, const Group& group, int required) {
    std::vector<HalfSubset> out(1, {0, 0});
    for (int a = begin; a < end; ++a) {
        if (a == required) {
            for (auto& entry : out) entry = {entry.mask | bit(a), group.add[entry.sum][a]};
            continue;
        }
        const auto count = out.size();
        for (size_t i = 0; i < count; ++i)
            out.push_back({out[i].mask | bit(a), group.add[out[i].sum][a]});
    }
    return out;
}

// Independent count by size and sum, conditioning on inclusion of required when it is nonzero.
static std::vector<Counts> counts(const Group& group, int required) {
    std::vector<Counts> by_sum(group.n);
    by_sum[required][required != 0] = 1;
    for (int a = 1; a < group.n; ++a) {
        if (a == required) continue;
        for (int k = group.n - 1; k > 0; --k)
            for (int r = 0; r < group.n; ++r)
                by_sum[group.add[r][a]][k] += by_sum[r][k - 1];
    }
    return by_sum;
}

static uint64_t total(const Counts& counts_by_size) {
    return std::accumulate(counts_by_size.begin(), counts_by_size.end(), uint64_t{0});
}

template <bool cyclic>
static void verify(const Group& group, int threads) {
    const auto beginning = std::chrono::steady_clock::now();
    const int n = group.n;
    const std::string name = group.name();
    const int split = (n + 1) / 2;
    const auto all_counts = counts(group, 0);
    const auto automorphisms = group.automorphisms();
    uint64_t directly_covered = 0, fully_covered = 0, representatives = 0;
    Mask treated_sums = 0;
    for (int target = 0; target < n; ++target) {
        if (treated_sums & bit(target)) continue;
        Mask sum_orbit = bit(target);
        std::vector<PermutedMasks> stabilizer;
        for (const auto& permutation : automorphisms) {
            sum_orbit |= bit(permutation[target]);
            if (permutation[target] == target) stabilizer.emplace_back(permutation);
        }
        treated_sums |= sum_orbit;

        const int required = group.neg[target];
        const auto lower = subsets(1, split, group, required);
        std::vector<std::vector<Mask>> upper(n);
        for (const auto& entry : subsets(split, n, group, required))
            upper[entry.sum].push_back(entry.mask);

        const auto expected = target ? counts(group, required)[target] : all_counts[0];
        std::vector<Counts> covered_by_worker(threads);
        std::vector<uint64_t> reps_by_worker(threads);
        std::atomic<size_t> next(0);
        auto worker = [&](int thread) {
            Counts covered{};
            uint64_t reps = 0;
            Search<cyclic> search{group, 0, 0, false, {}};
            constexpr size_t chunk = 64;
            for (;;) {
                const size_t begin = next.fetch_add(chunk, std::memory_order_relaxed);
                if (begin >= lower.size()) break;
                for (size_t i = begin; i < std::min(begin + chunk, lower.size()); ++i) {
                    const auto& left = lower[i];
                    for (Mask right : upper[group.add[target][group.neg[left.sum]]]) {
                        const Mask subset = left.mask | right;
                        unsigned fixes = 1;
                        bool least = true;
                        for (const auto& action : stabilizer) {
                            const Mask image = action(subset);
                            if (image < subset) {
                                least = false;
                                break;
                            }
                            fixes += image == subset;
                        }
                        if (!least) continue;

                        bool found = false;
                        for (int attempt = 0; attempt < 8; ++attempt) {
                            search.start = static_cast<int>((subset + 7 * attempt) % n);
                            search.budget = 20000;
                            search.exhausted = false;
                            found = search.dfs(subset, 0, bit(0) | bit(target), 0);
                            if (found || !search.exhausted) break;
                        }
                        const int k = size(subset);
                        if (!found || !search.valid(subset, k)) {
                            const char* cause = found ? "invalid witness" :
                                search.exhausted ? "search budget exhausted" : "no sequencing";
                            std::fprintf(stderr, "FAIL %s sum=%d subset=%#" PRIx64 " (%s)\n",
                                         name.c_str(), target, subset, cause);
                            std::exit(2);
                        }
                        covered[k] += (stabilizer.size() + 1) / fixes;
                        ++reps;
                    }
                }
            }
            covered_by_worker[thread] = covered;
            reps_by_worker[thread] = reps;
        };
        std::vector<std::thread> pool;
        for (int t = 0; t < threads; ++t) pool.emplace_back(worker, t);
        for (auto& thread : pool) thread.join();

        Counts covered{};
        for (const auto& row : covered_by_worker)
            for (int k = 0; k < n; ++k) covered[k] += row[k];
        if (covered != expected) {
            std::fprintf(stderr, "FAIL %s sum=%d weighted counts differ from the independent counts\n",
                         name.c_str(), target);
            std::exit(3);
        }

        for (Mask rest = sum_orbit; rest; rest &= rest - 1) fully_covered += total(all_counts[first(rest)]);
        const auto reps = std::accumulate(reps_by_worker.begin(), reps_by_worker.end(), uint64_t{0});
        representatives += reps;
        directly_covered += total(covered) * size(sum_orbit);
        std::printf("%s sum=%d sums_in_orbit=%d representatives=%" PRIu64 " covered=%" PRIu64 "\n",
                    name.c_str(), target, size(sum_orbit), reps, total(covered));
        std::fflush(stdout);
    }
    if (fully_covered != bit(n - 1)) {
        std::fprintf(stderr, "FAIL %s count of all subsets does not equal 2^(n-1)\n", name.c_str());
        std::exit(4);
    }
    const double seconds = std::chrono::duration<double>(std::chrono::steady_clock::now() - beginning).count();
    std::printf("PASS %s subsets=%" PRIu64 " representatives=%" PRIu64 " direct=%" PRIu64
                " reduced=%" PRIu64 " seconds=%.2f\n",
                name.c_str(), fully_covered, representatives, directly_covered, fully_covered - directly_covered, seconds);
    std::fflush(stdout);
}

int main(int argc, char** argv) {
    if (argc != 4) {
        std::fprintf(stderr, "usage: check_group_orbits MIN_ORDER MAX_ORDER THREADS\n"
                             "       check_group_orbits --group FIRST,SECOND THREADS\n");
        return 1;
    }
    const int threads = std::atoi(argv[3]);
    if (threads < 1) return 1;
    if (std::string(argv[1]) == "--group") {
        int a, b;
        char trailing;
        if (std::sscanf(argv[2], "%d,%d%c", &a, &b, &trailing) != 2 ||
            a < 2 || b < a || b > max_order / a) return 1;
        verify<false>(Group(a, b), threads);
    } else {
        const int min = std::atoi(argv[1]), max = std::atoi(argv[2]);
        if (min < 2 || max < min || max > max_order) return 1;
        for (int n = min; n <= max; ++n) verify<true>(Group(1, n), threads);
    }
}
