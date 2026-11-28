// Check the remaining critical-point sets for contraction ranks seven and eight.
#include "critical_weights.hpp"
#include <map>
#include <string>

using Values = std::array<int, 256>;
using Slice = std::array<int, 32>;
using Plane = std::array<int, 2>;

struct Model {
    int dimension, size, image, capacity, threshold;
    Values gradient{}, reduced{}, coordinates{};
    int width = 1, sections = 1, inner_dimension = 0;
    std::array<Slice, 32> slopes{};
    std::array<Values, 32> matches{};
    std::vector<Plane> null_planes;

    Model(int d, const Integers& terms, int line, int cut)
        : dimension(d), size(1 << d), image(line),
          capacity((1 << (9-d)) / (line ? 2 : 1)), threshold(cut) {
        for (int x = 0; x < size; ++x) {
            for (int m : terms) for (int bits = m; bits; bits &= bits-1) {
                int unit = bits & -bits, pair = m ^ unit;
                if ((x & pair) == pair) gradient[x] ^= unit;
            }
            reduced[x] = project(gradient[x]);
        }
        // Maximal coordinate subspace on which the projected quadratic map vanishes.
        int inner_mask = 0;
        for (int mask = 1; mask < size; ++mask) {
            int k = std::popcount(static_cast<unsigned>(mask));
            if (k <= inner_dimension) continue;
            bool zero = true;
            for (int v = mask; v; v = (v-1) & mask) if (reduced[v]) { zero = false; break; }
            if (zero) { inner_dimension = k; inner_mask = mask; }
        }
        width = 1 << inner_dimension;
        sections = size / width;
        require(width <= 32 && sections <= 32, "Dimensions of the two coordinate spaces");
        Integers basis;
        for (int part : {inner_mask, (size-1) ^ inner_mask})
            for (int bits = part; bits; bits &= bits-1) basis.push_back(bits & -bits);
        for (int x = 1; x < size; ++x)
            coordinates[x] = coordinates[x & (x-1)] ^ basis[first_bit(x)];
        for (int y = 0; y < sections; ++y) for (int z = 0; z < width; ++z) {
            int v = reduced[coordinates[y*width+z]] ^ reduced[coordinates[y*width]];
            slopes[y][z] = v;
            ++matches[z][v];
        }
        if (!image) find_null_planes();
    }

    int project(int value) const { return image ? std::min(value, value ^ image) : value; }

    void find_null_planes() {
        for (int a = 1; a < size; ++a) for (int b = a+1; b < size; ++b) {
            if ((a ^ b) < b) continue;
            Integers basis, span{0};
            std::array<bool,256> used{};
            used[0] = true;
            for (int x = 1; x < size; ++x) if (!used[x] && !parity(x&a) && !parity(x&b)) {
                basis.push_back(x);
                int n = static_cast<int>(span.size());
                for (int j = 0; j < n; ++j) { used[x^span[j]] = true; span.push_back(x^span[j]); }
            }
            require(static_cast<int>(basis.size()) == dimension-2, "Annihilator dimension");
            bool zero = true;
            for (int x : basis) for (int y : basis) for (int z : basis)
                if (parity((gradient[x^y] ^ gradient[x] ^ gradient[y]) & z)) zero = false;
            if (zero) null_planes.push_back({a,b});
        }
    }
};

void walsh(Values& w, int size) {
    for (int step = 1; step < size; step *= 2)
        for (int start = 0; start < size; start += 2*step)
            for (int i = start; i < start+step; ++i) {
                int a = w[i], b = w[i+step];
                w[i] = a+b;
                w[i+step] = a-b;
            }
}

Integers directions(const Integers& points) {
    Integers result;
    for (int x : points) result.push_back(x ^ points.front());
    std::sort(result.begin(), result.end());
    return result;
}

bool grid_geometry(const std::array<Integers,4>& layers, int center) {
    const auto& middle = layers[center];
    std::array<Integers,2> outer;
    int found = 0;
    for (int j = 0; j < 4; ++j) if (!layers[j].empty() && j != center) {
        if (layers[j].size() != 4 || found == 2) return false;
        outer[found++] = layers[j];
    }
    if (middle.size() != 18 || found != 2) return false;
    for (int d = 1; d < 128; ++d) {
        auto collapse = [d](const Integers& pts) {
            Integers result;
            for (int x : pts) result.push_back(std::min(x,x^d));
            std::sort(result.begin(),result.end());
            result.erase(std::unique(result.begin(),result.end()),result.end());
            return result;
        };
        Integers central = collapse(middle);
        if (central.size() != 9) continue;
        Integers a = collapse(outer[0]), b = collapse(outer[1]);
        if (a.size() != 4 || b.size() != 4) continue;
        Integers i_space = directions(a), j_space = directions(b);
        if (binary_rank(i_space) != 2 || binary_rank(j_space) != 2) continue;
        Integers basis{i_space[1],i_space[2],j_space[1],j_space[2]};
        if (binary_rank(basis) != 4) continue;
        for (int corner = 0; corner < 128; ++corner) {
            Integers grid;
            for (int i : i_space) if (i) for (int j : j_space) if (j) grid.push_back(corner^i^j);
            std::sort(grid.begin(),grid.end());
            if (grid != central) continue;
            basis.push_back(a[0]^corner); basis.push_back(b[0]^corner);
            if (binary_rank(basis) == 6) return true;
            basis.resize(4);
        }
    }
    return false;
}

struct Counts {
    std::int64_t leaves = 0, viable = 0, majority = 0, grid = 0, small = 0;
    Census weights;
};

void check_set(const Model& m, const Integers& points, Counts& c) {
    ++c.leaves;
    Values transform{};
    for (int x : points) transform[x] = 1;
    walsh(transform, m.size);
    int n = static_cast<int>(points.size());
    for (int h = 1; h < m.size; ++h)
        if (m.capacity * (n-std::abs(transform[h])) / 2 < 8) return;
    ++c.viable;
    for (auto [a,b] : m.null_planes) {
        int x = transform[a], y = transform[b], z = transform[a^b];
        int largest = (n + std::max({x+y+z,x-y-z,-x+y-z,-x-y+z})) / 4;
        if (m.capacity*(n-largest) < 32) { ++c.majority; return; }
    }
    require(m.dimension == 7 && !m.image, "Uncovered rank-eight critical set");
    if (n == 18) {
        Weights(points,7,0,c.weights).run();
        ++c.small;
        return;
    }
    require(n == 26, "Unexpected rank-seven critical set");
    for (auto [a,b] : m.null_planes) {
        std::array<Integers,4> layers;
        for (int x : points) layers[parity(a&x)+2*parity(b&x)].push_back(x);
        for (int center = 0; center < 4; ++center)
            if (layers[center].size() == 18 && grid_geometry(layers, center)) {
                ++c.grid;
                return;
            }
    }
    throw std::runtime_error("The remaining set fails the grid test");
}

// Extend one linear map on the inner coordinates over the quotient coordinates.
class Extensions {
    const Model& model;
    Counts& counts;
    Slice capacity, span{}, value{};
    std::array<std::array<std::uint32_t,256>,32> match{};
    std::array<Integers,32> values;

    void extend(int n, int occupied) {
        if (n == model.sections) {
            if (occupied < model.threshold) return;
            Integers points;
            for (int y = 0; y < model.sections; ++y)
                for (auto bits = match[y][value[y]]; bits; bits &= bits-1)
                    points.push_back(model.coordinates[y*model.width+first_bit(bits)]);
            require(static_cast<int>(points.size()) == occupied, "Outer interpolation count");
            check_set(model,points,counts);
            return;
        }
        require(n <= 16 && 2*n <= model.sections, "Proper binary quotient span");
        // For each coset t+B of the assigned span B, score every possible value at t.
        std::array<bool,32> visited{};
        for (int j = 0; j < n; ++j) visited[span[j]] = true;
        std::array<std::array<unsigned char,256>,32> scores{};
        Slice reps{}, maxima{};
        int groups = 0, bound = occupied;
        for (int t = 1; t < model.sections; ++t) if (!visited[t]) {
            int g = groups++;
            reps[g] = t;
            for (int j = 0; j < n; ++j) {
                int b = span[j], y = t^b; visited[y] = true;
                for (int v : values[y]) {
                    auto& score = scores[g][v^value[b]];
                    score += static_cast<unsigned char>(capacity[y]);
                    maxima[g] = std::max(maxima[g], static_cast<int>(score));
                }
            }
            bound += maxima[g];
        }
        if (bound < model.threshold) return;
        int best = 0, fewest = 257;
        for (int g = 0; g < groups; ++g) {
            int min_score = model.threshold - (bound-maxima[g]), possible = 0;
            for (int f = 0; f < model.size; ++f)
                if (model.project(f) == f && scores[g][f] >= min_score) ++possible;
            if (possible < fewest || (possible == fewest && maxima[g] > maxima[best])) {
                best = g; fewest = possible;
            }
        }
        int t = reps[best], needed = model.threshold - (bound-maxima[best]);
        for (int j = 0; j < n; ++j) span[n+j] = span[j]^t;
        for (int f = 0; f < model.size; ++f) if (model.project(f) == f && scores[best][f] >= needed) {
            for (int j = 0; j < n; ++j) value[span[j]^t] = value[span[j]]^f;
            extend(2*n, occupied+scores[best][f]);
        }
    }
public:
    Extensions(const Model& m, Counts& c, const Slice& linear, const Slice& cap)
        : model(m), counts(c), capacity(cap) {
        for (int y = 0; y < m.sections; ++y) if (cap[y])
            for (int j = 0; j < m.width; ++j) {
                int v = m.reduced[m.coordinates[y*m.width+j]] ^ linear[j];
                if (!match[y][v]) values[y].push_back(v);
                match[y][v] |= std::uint32_t{1} << j;
            }
    }
    void run() { extend(1,capacity[0]); }
};

void test_inner(const Model& m, Counts& counts, const Slice& linear, int rank) {
    int bound = 0;
    for (int j = 0; j < m.width; ++j) bound += m.matches[j][linear[j]];
    if (bound < m.threshold) return;
    Slice capacities{};
    bound = 0;
    for (int y = 0; y < m.sections; ++y) {
        int k = 0;
        for (int j = 0; j < m.width; ++j) k += linear[j] == m.slopes[y][j];
        if (k <= (m.width >> rank)) bound += (capacities[y] = k);
    }
    if (bound >= m.threshold) Extensions(m,counts,linear,capacities).run();
}

void maps_with_image(const Model& m, Counts& counts, int r, int a, int b) {
    int choices = 1 << r;
    std::array<int,4> image{0,a,b,a^b};
    for (int code = 0; code < (1 << (r*m.inner_dimension)); ++code) {
        Slice linear{};
        int selected = 0, n = code;
        for (int i = 0; i < m.inner_dimension; ++i) {
            int digit = n & (choices-1);
            n >>= r; selected |= 1 << digit;
            for (int j = 0; j < (1<<i); ++j) linear[(1<<i)+j] = linear[j]^image[digit];
        }
        if (r == 1 && !(selected & 2)) continue;
        if (r == 2 && std::popcount(static_cast<unsigned>(selected & 14)) < 2) continue;
        test_inner(m,counts,linear,r);
    }
}

int main(int argc, char** argv) {
    try {
        require(argc >= 10, "Usage: critical_slices dimension line threshold expected-leaves viable majority small grid terms...");
        int d = std::stoi(argv[1]), line = std::stoi(argv[2]), threshold = std::stoi(argv[3]);
        require(d == 7 || d == 8, "Dimension");
        Integers terms;
        for (int i = 9; i < argc; ++i) terms.push_back(std::stoi(argv[i]));
        const Model m(d,terms,line,threshold);
        require(m.size / 8 < threshold, "The rank-three inner bound");
        Counts c;
        maps_with_image(m,c,0,0,0);
        for (int a = 1; a < m.size; ++a) if (m.project(a) == a) {
            maps_with_image(m,c,1,a,0);
            for (int b = a+1; b < m.size; ++b) if (m.project(b) == b && b < (a^b))
                maps_with_image(m,c,2,a,b);
        }
        std::array<std::int64_t,5> actual{c.leaves,c.viable,c.majority,c.small,c.grid};
        for (int i = 0; i < 5; ++i)
            require(actual[i] == std::stoll(argv[4+i]), "Critical-set census differs");
        require(c.weights.tested == 180*c.small, "Eighteen-label weight census differs");
        std::cout << "Full assignments " << c.leaves << ", pass cuts " << c.viable
                  << ", majority " << c.majority << ", 18 labels " << c.small
                  << ", 26 labels " << c.grid << ", 18-label arrays " << c.weights.tested << ".\n";
    } catch (const std::exception& e) { std::cerr << e.what() << '\n'; return 1; }
}
