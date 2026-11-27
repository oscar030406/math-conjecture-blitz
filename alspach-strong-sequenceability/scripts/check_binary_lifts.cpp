// The Python driver supplies a certified 5-dimensional open path for each orbit.
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>

using Mask = std::uint32_t;
using Count = std::uint64_t;
constexpr Mask bit(int i) { return Mask{1} << i; }
int first(Mask m) { return __builtin_ctz(m); }  // m is nonzero
int size(Mask m) { return __builtin_popcount(m); }

// XOR with v permutes 32 bit positions. The high half is the low half XOR 16.
std::array<std::array<Mask, 65536>, 32> low{};
Mask translate(Mask points, int v) {
    Mask high = low[v][points >> 16];
    return low[v][points & 65535] | (v < 16 ? high << 16 : high >> 16);
}

struct Edge { int base, target; };
struct Matching {
    std::array<Edge, 16> edges;
    int length = 0;
    Mask used = 0;

    void add(int u, int v) {
        edges[length++] = {u, u ^ v};
        used |= bit(u) | bit(u ^ v);
    }
};

// Recompute differences and endpoints from the edges of the finished matching.
void check(Mask vertices, Mask colors, const Matching& matching, bool spare) {
    Mask endpoints = 0, seen_colors = 0;
    for (int j = 0; j < matching.length; ++j) {
        auto [u, w] = matching.edges[j];
        int v = u ^ w;
        Mask edge = bit(u) | bit(w);
        if (!(vertices & bit(u)) || !v || (endpoints & edge) || (seen_colors & bit(v)))
            throw std::logic_error("invalid edge in matching");
        endpoints |= edge;
        seen_colors |= bit(v);
    }
    if (seen_colors != colors || (spare && !(vertices & ~endpoints)))
        throw std::logic_error("wrong colors or no spare vertex");
}

struct Search {
    Mask vertices;
    bool spare;
    // Each edge has one eligible base even when both ends are path vertices.
    std::array<Mask, 32> bases{}, external{};
    Search(Mask vertices, bool spare) : vertices(vertices), spare(spare) {
        for (int v = 1; v < 32; ++v) {
            for (Mask m = vertices; m; m &= m-1) {
                int u = first(m);
                if (!(bases[v] & bit(u ^ v))) bases[v] |= bit(u);
            }
            external[v] = vertices & ~translate(vertices, v);
        }
    }

    Mask options(int v, Mask used) const {
        return bases[v] & ~(used | translate(used, v));
    }

    int pick(int v, Mask choices) const {
        Mask preferred = choices & external[v];
        return first(preferred ? preferred : choices);
    }

    // If a fixed partial matching cannot extend, build another from scratch.
    bool find(Mask colors, Matching& matching) const {
        if (size(vertices & ~matching.used) < size(colors) + int(spare)) return false;
        if (!colors) return true;
        int best = 0, least = 33;
        Mask choices = 0;
        for (Mask m = colors; m; m &= m-1) {
            int v = first(m);
            Mask available = options(v, matching.used);
            int count = size(available);
            if (!count) return false;
            if (count < least) {
                least = count;
                choices = available;
                best = v;
            }
        }
        Mask before = matching.used;
        while (choices) {
            int u = pick(best, choices);
            choices ^= bit(u);
            matching.add(u, best);
            if (find(colors ^ bit(best), matching)) return true;
            --matching.length;
            matching.used = before;
        }
        return false;
    }

    Count subsets(Mask remaining, int need, Mask colors, const Matching& previous) const {
        if (!need) {
            check(vertices, colors, previous, spare);
            return 1;
        }
        Count count = 0;
        for (int left = size(remaining); left >= need; --left) {
            int v = first(remaining);
            remaining &= remaining-1;
            Mask augmented = colors | bit(v);
            Matching next = previous;
            Mask choices = options(v, previous.used);
            if (choices) next.add(pick(v, choices), v);
            if (!choices || (spare && !(vertices & ~next.used))) {
                next = {};
                if (!find(augmented, next)) {
                    std::cerr << "vertices=" << vertices << " colors=" << augmented << '\n';
                    throw std::runtime_error("no matching for this path and color set");
                }
            }
            count += subsets(remaining, need-1, augmented, next);
        }
        return count;
    }
};

int main(int argc, char** argv) {
    if (argc != 4) return 2;
    int length = std::stoi(argv[1]), delta = std::stoi(argv[2]), pairs = std::stoi(argv[3]);
    if (length < 0 || length > 31 || pairs < 0 || pairs > 16 || pairs > 31-length ||
        (delta != 0 && delta != 1)) return 2;
    for (int v=0; v<32; ++v)
        for (Mask m=1; m<65536; ++m)
            low[v][m] = low[v][m & (m-1)] | bit(first(m) ^ v);
    Count total = 0;
    Mask steps, vertices;
    while (std::cin >> steps >> vertices) {
        if (size(steps) != length || (steps & 1) || !(vertices & 1) || size(vertices) != length+1)
            throw std::runtime_error("invalid path");
        total += Search(vertices, delta != 0).subsets(~(steps | 1u), pairs, 0, {});
    }
    std::cout << total << '\n';
}
