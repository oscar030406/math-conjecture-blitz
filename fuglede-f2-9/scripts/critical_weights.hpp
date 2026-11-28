// Doubly even weights on six- and seven-dimensional quotient labels.
#pragma once
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Mask = std::uint64_t;
using Integers = std::vector<int>;
using ThreeSpace = std::array<int, 7>;

void require(bool ok, const char* message) {
    if (!ok) throw std::runtime_error(message);
}

int parity(int value) { return std::popcount(static_cast<unsigned>(value)) % 2; }
int first_bit(Mask word) { return std::countr_zero(word); }
Mask single(int point) { return Mask{1} << point; }

int binary_rank(const Integers& rows) {
    std::array<int, 20> pivots{};
    int rank = 0;
    for (int v : rows) {
        while (v) {
            int i = std::bit_width(static_cast<unsigned>(v)) - 1;
            if (!pivots[i]) {
                pivots[i] = v;
                ++rank;
                break;
            }
            v ^= pivots[i];
        }
    }
    return rank;
}

std::vector<ThreeSpace> three_spaces(int dimension) {
    // The first two smallest independent members and the smallest outside their plane.
    std::vector<ThreeSpace> spaces;
    int n = 1 << dimension;
    for (int a = 1; a < n; ++a) for (int b = a + 1; b < n; ++b) {
        int ab = a ^ b;
        if (ab < b) continue;
        for (int c = ab + 1; c < n; ++c) {
            if (std::min({a ^ c, b ^ c, ab ^ c}) >= c)
                spaces.push_back({a, b, ab, c, a ^ c, b ^ c, ab ^ c});
        }
    }
    return spaces;
}

struct Equation { int mask, value; };

Integers solve_binary(const std::vector<Equation>& equations, int n) {
    std::vector<Equation> pivots(n, {0, 0});
    for (auto equation : equations) {
        while (equation.mask) {
            int i = std::bit_width(static_cast<unsigned>(equation.mask)) - 1;
            if (!pivots[i].mask) {
                pivots[i] = equation;
                break;
            }
            equation.mask ^= pivots[i].mask;
            equation.value ^= pivots[i].value;
        }
        if (!equation.mask && equation.value) return {};
    }
    Integers solutions{0};
    for (int i = 0; i < n; ++i) {
        if (pivots[i].mask) {
            for (int& x : solutions)
                if (parity(x & pivots[i].mask) != pivots[i].value) x |= 1 << i;
        } else {
            int size = static_cast<int>(solutions.size());
            for (int j = 0; j < size; ++j) solutions.push_back(solutions[j] | (1 << i));
        }
    }
    return solutions;
}

std::vector<Integers> tetrahedra(const Integers& labels) {
    std::vector<Integers> result;
    for (int a : labels) for (int b : labels) for (int c : labels)
        if (0 < a && a < b && b < c && (a ^ b) != c) result.push_back({0, a, b, c});
    return result;
}

bool is_product(const Integers& labels) {
    if (labels.size() != 16) return false;
    Mask target = 0;
    for (int x : labels) target |= single(x);
    auto factors = tetrahedra(labels);
    for (const auto& a : factors) for (const auto& b : factors) {
        Mask sums = 0;
        for (int x : a) for (int y : b) sums |= single(x ^ y);
        if (sums == target) return true;  // The 16 labels span six dimensions.
    }
    return false;
}

struct Census {
    std::int64_t tested = 0, flat = 0, cut = 0, support = 0, product = 0;
    std::array<int, 15> form_types{};
    std::array<std::vector<ThreeSpace>, 2> spaces{three_spaces(6), three_spaces(7)};
};

class Weights {
    const Integers& labels;
    const int n, dimension, capacity, required;
    Census& count;
    Integers rows, masses;
    std::vector<std::array<int, 4>> faces;

    void test() {
        int occupied = 0, full = 0, seven = 0;
        for (int i = 0; i < n; ++i) {
            if (masses[i]) occupied |= 1 << i;
            full += masses[i] == capacity;
            seven += masses[i] == 7;
        }
        if ((occupied & required) != required) return;
        ++count.tested;
        if (capacity == 8 && full && seven) { ++count.flat; return; }
        if (capacity == 4 && full >= 3) {
            for (auto [a, b, c, d] : faces)
                if (masses[a] + masses[b] + masses[c] + masses[d] >= 15) {
                    ++count.flat;
                    return;
                }
        }

        std::array<int, 128> walsh{};
        int size = 1 << dimension;
        for (int i = 0; i < n; ++i) walsh[labels[i]] = masses[i];
        for (int step = 1; step < size; step *= 2) {
            for (int start = 0; start < size; start += 2 * step)
                for (int i = start; i < start + step; ++i) {
                    int a = walsh[i], b = walsh[i + step];
                    walsh[i] = a + b;
                    walsh[i + step] = a - b;
                }
        }
        for (int i = 1; i < size; ++i)
            if (std::abs(walsh[i]) > 48) { ++count.cut; return; }
        for (const auto& space : count.spaces[dimension - 6]) {
            bool good = true;
            for (int v : space) if (!walsh[v]) { good = false; break; }
            if (good) { ++count.support; return; }
        }
        require(dimension == 6 && n == 16 &&
                std::all_of(masses.begin(), masses.end(), [](int m) { return m == 4; }) &&
                is_product(labels), "Unresolved label array");
        ++count.product;
    }

    void add_fours(const Integers& choices, int start, int left, int full_cell) {
        if (!left) { test(); return; }
        for (int i = start; i + left <= static_cast<int>(choices.size()); ++i) {
            int j = choices[i];
            if (j == full_cell) continue;
            masses[j] += 4;
            add_fours(choices, i + 1, left - 1, full_cell);
            masses[j] -= 4;
        }
    }

public:
    Weights(const Integers& points, int dim, int mandatory, Census& census)
        : labels(points), n(static_cast<int>(points.size())), dimension(dim),
          capacity(1 << (9 - dim)), required(mandatory), count(census), masses(n) {
        require(n <= 20 && (dim == 6 || dim == 7), "Unexpected critical model");
        rows.push_back((1 << n) - 1);
        for (int j = 0; j < dimension; ++j) {
            int row = 0;
            for (int i = 0; i < n; ++i) if ((labels[i] >> j) & 1) row |= 1 << i;
            rows.push_back(row);
        }
        if (dim == 7)
            for (int a = 0; a < n; ++a) for (int b = a + 1; b < n; ++b)
                for (int c = b + 1; c < n; ++c) for (int d = c + 1; d < n; ++d)
                    if (!(labels[a] ^ labels[b] ^ labels[c] ^ labels[d]))
                        faces.push_back({a, b, c, d});
    }

    void run() {
        std::vector<Equation> quadratic;
        for (int a : rows) for (int b : rows) quadratic.push_back({a & b, 0});
        for (int low : solve_binary(quadratic, n)) {
            std::vector<Equation> linear;
            for (int row : rows) {
                int intersection = std::popcount(static_cast<unsigned>(row & low));
                linear.push_back({row, (intersection / 2) % 2});
            }
            for (int middle : solve_binary(linear, n)) {
                int total = 0;
                Integers choices;
                for (int j = 0; j < n; ++j) {
                    masses[j] = ((low >> j) & 1) + 2 * ((middle >> j) & 1);
                    total += masses[j];
                    if (masses[j] + 4 <= capacity) choices.push_back(j);
                }
                if (total > 64 || (64 - total) % 4) continue;
                int left = (64 - total) / 4;
                add_fours(choices, 0, left, -1);
                // Two full cells of size eight already give an affine four-flat.
                if (capacity == 8 && left >= 2)
                    for (int j : choices) if (!masses[j]) {
                        masses[j] = 8;
                        add_fours(choices, 0, left - 2, j);
                        masses[j] = 0;
                    }
            }
        }
    }
};
