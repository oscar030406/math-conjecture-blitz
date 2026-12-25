// The three label bits are (a,t,b). In a horizontal vector the successive
// pairs of bits specify the first symplectic plane, the middle plane W and
// the last symplectic plane. The four stacks are indexed by a + 2*b.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <tuple>
#include <utility>
#include <vector>

using Mask = std::uint64_t;
using Caps = std::array<int, 4>;
using Shape = std::array<int, 2>;

void require(bool value, const char* message) {
    if (!value) throw std::runtime_error(message);
}

int dot(int a, int b) { return std::popcount(unsigned(a & b)) % 2; }
Mask bit(int x) { return Mask(1) << x; }

int polar(int x, int z) {
    int swapped = ((x & 17) << 1) | ((x & 34) >> 1);
    return swapped & ((z & 1 ? 3 : 0) | (z & 2 ? 48 : 0));
}

// A quadratic with nontrivial slope on a known radical direction has sum zero.
// For all other terms use the unsigned Gauss bound from the full polar radical.
int capacity(Mask K, int phase, int t) {
    static std::map<std::tuple<Mask,int,int>, int> cache;
    auto key = std::make_tuple(K, phase, t);
    if (auto found = cache.find(key); found != cache.end()) return found->second;
    int total = 0, size = std::popcount(K);
    for (int q = 0; q < 4; ++q) {
        bool cancels = false;
        int radical_size = 0;
        for (Mask vbits = K; vbits; vbits &= vbits - 1) {
            int v = std::countr_zero(vbits);
            if ((v & ~12) == 0) {
                int middle = v >> 2;
                int slope = dot(phase & 3, middle) | (dot(phase >> 2, middle) << 1);
                if (dot(q, slope ^ (t ? middle : 0))) cancels = true;
            }
            bool in_radical = true;
            int row = polar(v, q);
            for (Mask xbits = K; xbits && in_radical; xbits &= xbits - 1)
                in_radical = dot(row, std::countr_zero(xbits)) == 0;
            radical_size += in_radical;
        }
        if (!cancels) {
            int rank = std::countr_zero(unsigned(size / radical_size));
            total += size >> (rank / 2);
        }
    }
    return cache[key] = total / 4;
}

int directions(int set) {
    int result = 0;
    for (int i = 0; i < 4; ++i)
        for (int j = 0; j < 4; ++j)
            if ((set >> i & 1) && (set >> j & 1)) result |= 1 << (i ^ j);
    return result;
}

int annihilator(int set) {
    int result = 0;
    for (int i = 0; i < 4; ++i) {
        bool perpendicular = true;
        for (int j = 0; j < 4; ++j)
            if ((set >> j & 1) && dot(i,j)) perpendicular = false;
        if (perpendicular) result |= 1 << i;
    }
    return result;
}

int slice_size(int occupied, const Caps& caps) {
    int best = -1000;
    for (int residue : {0, 2}) {
        if (occupied != 15 && residue != 0) continue;
        std::array<int, 4> sizes{};
        int total = 0;
        bool valid = true;
        for (int z = 0; z < 4; ++z) {
            if (!(occupied >> z & 1)) continue;
            int n = caps[z] - (caps[z] - residue + 4) % 4;
            if (n <= 0 || (occupied != 15 && n < 8)) valid = false;
            sizes[z] = n;
            total += n;
        }
        if (occupied == 15) {
            std::sort(sizes.begin(), sizes.end());
            if (sizes[0] + sizes[1] < 8) valid = false;
        }
        if (valid) best = std::max(best, total);
    }
    return best;
}

struct Search {
    std::array<Mask, 64> perpendicular{};
    std::array<std::vector<Shape>, 16> shapes;
    std::array<int, 3> totals{}, least{};
    std::array<std::array<int, 3>, 3> passes{};
    std::vector<std::array<int, 4>> terminal;

    Search() {
        for (int u = 0; u < 64; ++u)
            for (int x = 0; x < 64; ++x)
                if (!dot(u, x)) perpendicular[u] |= bit(x);
        for (int s = 1; s < 16; ++s)
            for (int t = 1; t < 16; ++t) {
                int first = directions(s), second = directions(t);
                if (annihilator(first | second) == 1)
                    shapes[annihilator(first & second)].push_back({s, t});
            }
    }

    // M(x) = p (a.x) + q (b.x). Zero entries cover lower ranks.
    void inspect(int r, int p, int q, int a, int b) {
        ++totals[r];
        std::array<Mask, 4> kernels{}, translations{};
        Caps coarse{};
        int middle_kernel = 0;
        for (int z = 0; z < 4; ++z) {
            int middle = 4 * z;
            if (((dot(middle,p) ? a : 0) ^ (dot(middle,q) ? b : 0)) == 0)
                middle_kernel |= 1 << z;
            for (int x = 0; x < 64; ++x) {
                int y = (dot(a,x) ? p : 0) ^ (dot(b,x) ? q : 0) ^ polar(x,z);
                if (!y) kernels[z] |= bit(x);
                translations[z] |= bit(y ^ middle);
            }
            if (std::popcount(kernels[z]) > (64 >> r)) return;
            coarse[z] = capacity(kernels[z], 0, 0);
        }
        ++least[r];
        std::vector<Shape> allowed;
        for (Shape shape : shapes[middle_kernel]) {
            Mask shared = ~Mask(0);
            for (int z = 0; z < 4; ++z)
                if ((shape[0] & shape[1]) >> z & 1) shared &= translations[z];
            if (shared && slice_size(shape[0],coarse) + slice_size(shape[1],coarse) >= 64)
                allowed.push_back(shape);
        }
        if (allowed.empty()) return;
        ++passes[r][0];

        bool second = false, third = false;
        for (int l = 0; l < 64; ++l) {
            std::array<Mask, 4> restricted{};
            Caps cut{};
            for (int z = 0; z < 4; ++z) {
                restricted[z] = kernels[z] & perpendicular[l ^ (4*z)];
                cut[z] = capacity(restricted[z], 0, 0);
            }
            for (Shape shape : allowed) {
                if (slice_size(shape[0],cut) + slice_size(shape[1],cut) < 64) continue;
                second = true;
                for (int phase = 0; phase < 16; ++phase) {
                    int total = 0;
                    for (int t = 0; t < 2; ++t) {
                        Caps caps{};
                        for (int z = 0; z < 4; ++z) caps[z] = capacity(restricted[z],phase,t);
                        total += slice_size(shape[t], caps);
                    }
                    if (total >= 64) {
                        require(r == 0 && total == 64, "Unexpected terminal matrix");
                        const Caps full = {36,6,6,2}, single = {16,4,4,1};
                        for (int t = 0; t < 2; ++t)
                            for (int z = 0; z < 4; ++z)
                                require(capacity(restricted[z],phase,t) ==
                                        (shape[t] == 15 ? full : single)[z],
                                        "Terminal layer capacities");
                        third = true;
                        terminal.push_back({l, phase, shape[0], shape[1]});
                    }
                }
            }
        }
        passes[r][1] += second;
        passes[r][2] += third;
    }
};

struct Plane {
    int a, b, flags;
};

int main() {
    std::vector<Plane> planes;
    for (int a = 1; a < 64; ++a)
        for (int b = a + 1; b < 64; ++b) {
            if (b >= (a ^ b)) continue;
            int flags = 0;
            for (int u = 1; u <= 3; ++u)
                for (int v = 1; v <= 3; ++v) {
                    int evaluations = 0;
                    for (int x : {u, 4, 8, 16*v})
                        evaluations |= 1 << (dot(a,x) | (dot(b,x) << 1));
                    if (std::popcount(unsigned(evaluations & 14)) >= 2)
                        flags |= 1 << (3*(u-1) + v-1);
                }
            planes.push_back({a,b,flags});
        }
    require(planes.size() == 651, "Six-space plane count");
    Search search;
    search.inspect(0,0,0,0,0);
    for (int p = 1; p < 64; ++p)
        for (int a = 1; a < 64; ++a) search.inspect(1,p,0,a,0);
    for (const Plane& image : planes)
        for (const Plane& rows : planes) {
            if (image.flags & rows.flags) continue;
            for (int a : {rows.a, rows.b, rows.a ^ rows.b})
                for (int b : {rows.a, rows.b, rows.a ^ rows.b})
                    if (a != b) search.inspect(2,image.a,image.b,a,b);
        }
    const std::array<int,3> totals = {1,3969,15600}, least = {1,3969,14872};
    const std::array<std::array<int,3>,3> passes = {{{1,1,1},{396,12,0},{36,0,0}}};
    require(search.totals == totals && search.least == least && search.passes == passes,
            "Horizontal rank census");
    std::sort(search.terminal.begin(), search.terminal.end());
    const std::vector<std::array<int,4>> expected = {{0,0,15,1},{0,9,1,15}};
    require(search.terminal == expected, "Terminal labels, slopes and occupied slices");
    for (int r = 0; r < 3; ++r)
        std::cout << "Horizontal rank " << r << ": " << totals[r] << " matrices, " << least[r]
                  << " of least rank, "
                  << passes[r][0] << ", " << passes[r][1] << ", " << passes[r][2] << " survive.\n";
    std::cout << "Both terminal configurations use the zero matrix and exchange the two slices.\n";
}
