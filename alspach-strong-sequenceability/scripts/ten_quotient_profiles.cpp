// Enumerate generating label profiles for the ten- through twelve-element proofs.
// OPEN rows are inputs to the remaining proofs. An invariant violation is fatal.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

#ifndef SEQUENCING_LENGTH
#define SEQUENCING_LENGTH 10
#endif
constexpr int length = SEQUENCING_LENGTH;
constexpr int max_order = 31;
using Count = std::uint64_t;
using Mask = std::uint32_t;
using Word = std::vector<int>;
using Row = std::array<unsigned char, max_order>;

static_assert(length >= 10 && length <= 12);
static_assert(max_order < std::numeric_limits<Mask>::digits);

static Mask bit(int i) { return Mask(1) << i; }
static int size(Mask mask) { return __builtin_popcount(mask); }
static int first(Mask mask) { return __builtin_ctz(mask); }

static Count choose(int n, int r) {
    if (r > n) return 0;
    Count result = 1;
    for (int j = 1; j <= r; ++j) result = result * (n - r + j) / j;
    return result;
}

static std::string csv(const Word& values) {
    std::string result;
    for (int x : values) {
        if (!result.empty()) result += ',';
        result += std::to_string(x);
    }
    return result;
}

struct Group {
    Word factors;
    int order = 1;
    std::array<Row, max_order> add{};
    std::vector<Row> automorphisms;

    explicit Group(const Word& sizes) : factors(sizes) {
        for (int d : factors) order *= d;
        if (order > max_order) throw std::logic_error("group exceeds table size");
        for (int a = 0; a < order; ++a) {
            for (int b = 0; b < order; ++b) {
                int place = 1;
                for (int d : factors) {
                    add[a][b] += place * ((a / place % d + b / place % d) % d);
                    place *= d;
                }
            }
        }
        Row image{};
        extend_map(0, 1, bit(0), image);
    }

    // The next basis element of order d must map to an element killed by d
    // whose coset modulo the preceding images has order exactly d.
    void extend_map(int index, int width, Mask used, Row& image) {
        if (index == static_cast<int>(factors.size())) {
            automorphisms.push_back(image);
            return;
        }
        int d = factors[index];
        for (int y = 1; y < order; ++y) {
            int multiple = y;
            Mask enlarged = used;
            int j = 1;
            for (; j < d; ++j) {
                if (used & bit(multiple)) break;
                for (int a = 0; a < width; ++a) {
                    int value = add[multiple][image[a]];
                    image[j * width + a] = value;
                    enlarged |= bit(value);
                }
                multiple = add[multiple][y];
            }
            if (j == d && multiple == 0) extend_map(index + 1, width * d, enlarged, image);
        }
    }

    // Return zero if some image has lexicographically larger multiplicities.
    Count canonical_stabilizer(const Row& counts) const {
        Count equal = 0;
        for (const Row& image : automorphisms) {
            int i = 1;
            while (i < order && counts[image[i]] == counts[i]) ++i;
            if (i == order) ++equal;
            else if (counts[image[i]] > counts[i]) return 0;
        }
        return equal;
    }

    Mask adjoin(Mask subgroup, int x) const {
        Mask result = subgroup;
        for (int y = x; !(subgroup & bit(y)); y = add[y][x]) {
            for (Mask left = subgroup; left; left &= left - 1) result |= bit(add[y][first(left)]);
        }
        return result;
    }

    // Count all labelled profiles independently of the automorphism action.
    // Assign the nonzero steps inside each subgroup, then remove its proper
    // subgroups in ascending order. The index of the result is the zero count.
    std::array<Count, length + 1> expected() const {
        std::vector<Mask> subgroups{bit(0)};
        for (std::size_t i = 0; i < subgroups.size(); ++i) {
            Mask s = subgroups[i];
            for (int x = 1; x < order; ++x) {
                Mask larger = adjoin(s, x);
                if (std::find(subgroups.begin(), subgroups.end(), larger) == subgroups.end())
                    subgroups.push_back(larger);
            }
        }
        std::sort(subgroups.begin(), subgroups.end(), [](Mask a, Mask b) { return size(a) < size(b); });
        std::vector<std::array<Count, length + 1>> exact(subgroups.size());
        for (std::size_t i = 0; i < subgroups.size(); ++i) {
            for (int z = 0; z <= length; ++z) {
                int n = size(subgroups[i]), outside = length - z;
                Count total = n == 1 ? (outside == 0) : choose(n + outside - 2, outside);
                for (std::size_t j = 0; j < i; ++j) if ((subgroups[j] & subgroups[i]) == subgroups[j]) {
                    if (total < exact[j][z]) throw std::logic_error("subgroup inversion underflow");
                    total -= exact[j][z];
                }
                exact[i][z] = total;
            }
        }
        return exact.back();
    }
};

// Try the nonzero projected steps with multiplicity. The last vertex may
// equal the starting zero. The node budget is a bound on search effort only.
static bool find_path(const Group& g, const Row& counts, int limit) {
    int outside = length - counts[0], total = 0;
    for (int h = 1; h < g.order; ++h)
        for (int j = 0; j < counts[h]; ++j) total = g.add[total][h];
    if (outside + (total != 0) > g.order) return false;
    Row left = counts;
    Word path;
    int nodes = 0;
    auto search = [&](auto&& self, int sum, int depth, Mask used) -> bool {
        if (depth == outside) return true;
        if (nodes == limit) return false;
        ++nodes;
        for (int h = 1; h < g.order; ++h) if (left[h]) {
            int next = g.add[sum][h];
            if (length == 12 && total && next == total && depth + 1 < outside) continue;
            if ((used & bit(next)) && !(depth + 1 == outside && next == 0)) continue;
            --left[h];
            path.push_back(h);
            if (self(self, next, depth + 1, used | bit(next))) return true;
            ++left[h];
            path.pop_back();
            if (nodes == limit) break;
        }
        return false;
    };
    if (!search(search, 0, 0, bit(0))) return false;
    Row wanted = counts, actual{};
    wanted[0] = 0;
    for (int h : path) ++actual[h];
    if (actual != wanted) throw std::logic_error("incorrect path multiplicities");
    for (int i = 0; i < outside; ++i) {
        int sum = 0;
        for (int j = i; j < outside; ++j) {
            sum = g.add[sum][path[j]];
            if (sum == 0 && (i != 0 || j + 1 != outside)) throw std::logic_error("proper zero interval");
        }
    }
    return true;
}

static std::vector<Mask> zero_intervals(const Group& g, const Word& w) {
    std::vector<Mask> result;
    for (int i = 0; i < length; ++i) {
        int sum = 0;
        Mask interval = 0;
        for (int j = i; j < length; ++j) {
            sum = g.add[sum][w[j]];
            interval |= bit(j);
            if (sum == 0 && i < j && j - i + 1 < length) result.push_back(interval);
        }
    }
    return result;
}

// The ordinary rule constructs priorities backwards. In forward assignment
// order every newly determined zero-label interval forbids at most one value.
static bool ordinary_choices(const std::vector<Mask>& intervals, const Word& w, Word& order) {
    if (intervals.size() >= std::numeric_limits<Count>::digits) return false;
    std::array<Count, length> hit{};
    for (std::size_t j = 0; j < intervals.size(); ++j)
        for (Mask m = intervals[j]; m; m &= m - 1) hit[first(m)] |= Count(1) << j;
    Count pending = (Count(1) << intervals.size()) - 1;
    Mask chosen = 0;
    std::array<int, length> picked{};
    for (int j = 0; j < length; ++j) {
        int i = 0;
        for (; i < length; ++i)
            if (!(chosen & bit(i)) && __builtin_popcountll(hit[i] & pending) <= picked[i]) break;
        if (i == length) return false;
        order.push_back(i);
        chosen |= bit(i);
        pending &= ~hit[i];
        for (int t = 0; t < length; ++t) if (w[t] == w[i]) ++picked[t];
    }
    std::reverse(order.begin(), order.end());
    return true;
}

// For a partly assigned fiber the sum inside an interval is known as soon as
// either side has no free positions. Singleton fibers need no assignment.
struct FiberChoices {
    std::array<Mask, length> fiber{};
    Mask varying = 0;
    std::vector<std::vector<std::pair<Mask, Mask>>> cuts;
    std::array<int, 1 << length> known, next;

    bool prepare(const Word& w, const std::vector<Mask>& intervals) {
        for (int i = 0; i < length; ++i) {
            for (int j = 0; j < length; ++j)
                if (w[i] == w[j]) fiber[i] |= bit(j);
            if (size(fiber[i]) >= 2) varying |= bit(i);
        }
        for (Mask interval : intervals) {
            cuts.emplace_back();
            for (Mask m = varying; m;) {
                Mask same = fiber[first(m)];
                m &= ~same;
                Mask in = same & interval, out = same & ~interval;
                if (in && out) cuts.back().emplace_back(in, out);
            }
            if (cuts.back().empty()) return false;
        }
        known.fill(-1);
        next.fill(-2);
        return true;
    }

    int determined(Mask free) {
        int& result = known[free];
        if (result != -1) return result;
        result = 0;
        for (const auto& cut : cuts) {
            bool fixed = true;
            for (auto [in, out] : cut) if ((in & free) && (out & free)) { fixed = false; break; }
            result += fixed;
        }
        return result;
    }

    bool solve(Mask free) {
        if (!free) return true;
        int& slot = next[free];
        if (slot != -2) return slot >= 0;
        int old = determined(free);
        for (Mask m = free; m; m &= m - 1) {
            int i = first(m);
            Mask tail = free ^ bit(i);
            if (determined(tail) - old < size(free & fiber[i]) && solve(tail)) {
                slot = i;
                return true;
            }
        }
        slot = -1;
        return false;
    }
};

// Replay a certificate from assignment times. This uses equal quotient
// prefixes instead of the interval masks or subset DP used in the searches.
static void verify_assignment(const Group& g, const Row& counts, const Word& w,
                              const Word& order, bool use_fiber_totals) {
    Row actual{};
    std::array<int, length> time{};
    std::array<int, length + 1> prefix{}, activated{};
    for (int i = 0; i < length; ++i) {
        ++actual[w[i]];
        prefix[i + 1] = g.add[prefix[i]][w[i]];
    }
    if (actual != counts) throw std::logic_error("incorrect assignment multiplicities");
    for (std::size_t t = 0; t < order.size(); ++t) {
        int i = order[t];
        if (i < 0 || i >= length || time[i]) throw std::logic_error("invalid assignment order");
        time[i] = static_cast<int>(t) + 1;
    }
    for (int i = 0; i < length; ++i) {
        bool required = !use_fiber_totals || counts[w[i]] > 1;
        if ((time[i] != 0) != required) throw std::logic_error("missing or extra assignment");
    }
    for (int a = 0; a < length; ++a) {
        for (int b = a + 2; b <= length; ++b) {
            if (b - a == length || prefix[a] != prefix[b]) continue;
            int when = 0;
            if (use_fiber_totals) {
                std::array<int, max_order> inside{}, outside{};
                for (int i = 0; i < length; ++i) {
                    int& last = (a <= i && i < b) ? inside[w[i]] : outside[w[i]];
                    last = std::max(last, time[i]);
                }
                for (int h = 0; h < g.order; ++h)
                    when = std::max(when, std::min(inside[h], outside[h]));
            } else {
                when = *std::max_element(time.begin() + a, time.begin() + b);
            }
            if (!when) throw std::logic_error("unprotected constant interval");
            ++activated[when];
        }
    }
    Row assigned{};
    for (std::size_t t = 0; t < order.size(); ++t) {
        int h = w[order[t]];
        if (activated[t + 1] + assigned[h] >= counts[h]) throw std::logic_error("fiber exhausted");
        ++assigned[h];
    }
}

// Keep the two deterministic word streams used to construct the certificates.
// When all distinct words fit the budget they are tried in lexicographic order.
static bool find_assignment(const Group& g, const Row& counts, bool use_fiber_totals, int budget) {
    int capacity = 0;
    for (int h = 0; h < g.order; ++h) capacity += counts[h] * (counts[h] - 1) / 2;
    if (length == 12) {
        int total = 0;
        for (int h = 1; h < g.order; ++h)
            for (int j = 0; j < counts[h]; ++j) total = g.add[total][h];
        // Allocate the prefix vertices as evenly as possible among quotient vertices.
        int base = (length + 1) / g.order, remainder = (length + 1) % g.order;
        int lower = g.order * base * (base - 1) / 2 + remainder * base - counts[0] - (total == 0);
        if (lower > capacity) return false;
    }
    Count state = use_fiber_totals ? 123456789ULL : 0x9e3779b97f4a7c15ULL;
    Count permutations = 1;
    Word sorted;
    for (int h = 0; h < g.order; ++h) {
        permutations *= choose(static_cast<int>(sorted.size()) + counts[h], counts[h]);
        for (int j = 0; j < counts[h]; ++j) {
            sorted.push_back(h);
            state = (state ^ static_cast<unsigned>(h + 1)) * 1099511628211ULL;
        }
    }
    auto random = [&]() {
        state ^= state >> 12;
        state ^= state << 25;
        state ^= state >> 27;
        return state * 2685821657736338717ULL;
    };
    Word w = sorted;
    for (Count trial = 0; trial < std::min<Count>(budget, permutations); ++trial) {
        if (trial && permutations <= static_cast<Count>(budget)) {
            std::next_permutation(w.begin(), w.end());
        } else if (trial) {
            w = sorted;
            for (int i = length - 1; i > 0; --i) std::swap(w[i], w[random() % (i + 1)]);
        }
        auto intervals = zero_intervals(g, w);
        if (static_cast<int>(intervals.size()) > capacity) continue;
        Word order;
        if (use_fiber_totals) {
            FiberChoices choices;
            if (!choices.prepare(w, intervals) || !choices.solve(choices.varying)) continue;
            for (Mask free = choices.varying; free;) {
                int i = choices.next[free];
                order.push_back(i);
                free ^= bit(i);
            }
        } else if (!ordinary_choices(intervals, w, order)) {
            continue;
        }
        verify_assignment(g, counts, w, order, use_fiber_totals);
        return true;
    }
    return false;
}

struct Scan {
    const Group& g;
    const std::string name;
    Row counts{};
    Count representatives = 0, weight = 0, small = 0, path = 0, greedy = 0;
    Count deep_path = 0, fibers = 0, open = 0;

    explicit Scan(const Group& group) : g(group), name(csv(g.factors)) {}

    void classify(int outside, Count stabilizer) {
        if (g.automorphisms.size() % stabilizer) throw std::logic_error("invalid orbit size");
        ++representatives;
        weight += g.automorphisms.size() / stabilizer;
        const bool extra_round = length == 11 && g.order >= 9;
        if (outside <= 2) ++small;
        else if (find_path(g, counts, 1000)) ++path;
        else if (find_assignment(g, counts, false, 32)) ++greedy;
        else if (find_path(g, counts, 120000)) ++deep_path;
        else if (find_assignment(g, counts, true, 800)) ++fibers;
        else if (extra_round && find_path(g, counts, 10000000)) ++deep_path;
        else if (extra_round && find_assignment(g, counts, true, 500000)) ++fibers;
        else if (length == 12 && g.order >= 5 && find_assignment(g, counts, false, 200000)) ++greedy;
        else if (length == 12 && g.order >= 5 && find_path(g, counts, 10000000)) ++deep_path;
        else if (length == 12 && g.order >= 5 && find_assignment(g, counts, true, 1000000)) ++fibers;
        else {
            ++open;
            std::cout << "OPEN H=" << name << " counts="
                      << csv(Word(counts.begin(), counts.begin() + g.order)) << '\n';
        }
    }

    // Deleting the largest label of a canonical sorted word gives a canonical
    // prefix. An image that improves the prefix also improves the entire word:
    // inserting the image of the last label can only decrease its sorted prefix.
    void extend(int remaining, int lower, Mask subgroup, int outside) {
        for (int h = lower; h < g.order; ++h) {
            Mask span = g.adjoin(subgroup, h);
            if (remaining == 1 && span != bit(g.order) - 1) continue;
            ++counts[h];
            Count stabilizer = g.canonical_stabilizer(counts);
            if (stabilizer) {
                if (remaining == 1) classify(outside, stabilizer);
                else extend(remaining - 1, h, span, outside);
            }
            --counts[h];
        }
    }

    void run() {
        auto expected = g.expected();
        for (int z = 0; z <= length; ++z) {
            counts[0] = z;
            Count start = weight;
            if (z < length) extend(length - z, 1, bit(0), length - z);
            if (weight - start != expected[z]) throw std::logic_error("wrong orbit weight in " + name);
        }
        if (small + path + greedy + deep_path + fibers + open != representatives)
            throw std::logic_error("classification count mismatch");
        std::cout << "COVERED H=" << name << " representatives=" << representatives
                  << " weight=" << weight << " small=" << small << " path=" << path
                  << " greedy=" << greedy << " deep_path=" << deep_path
                  << " fibers=" << fibers << " open=" << open << std::endl;
    }
};

int main() {
    try {
        const std::vector<Word> quotients = length == 10 ? std::vector<Word>{
            {2}, {3}, {4}, {2,2}, {6}, {5}, {7}, {11}, {13}, {17}, {19},
            {8}, {2,4}, {2,2,2}, {9}, {3,3}, {12}, {2,6}
        } : std::vector<Word>{
            {3}, {4}, {2,2}, {6}, {8}, {2,4}, {2,2,2}, {5}, {7}, {9}, {3,3},
            {11}, {12}, {2,6}, {13}, {16}, {2,8}, {4,4}, {2,2,4}, {2,2,2,2},
            {17}, {19}, {23}, {29}, {31}
        };
        for (const Word& factors : quotients) {
            Group g(factors);
            Scan(g).run();
        }
    } catch (const std::exception& e) {
        std::cerr << "ERROR " << e.what() << '\n';
        return 1;
    }
    return 0;
}
