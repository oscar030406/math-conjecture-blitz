// Cross-check the numbers of subset orbits with Burnside's lemma.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>

using Permutation = std::array<unsigned, 32>;
using CycleCounts = std::map<std::vector<unsigned>, std::uint64_t>;

void count_cycles(const Permutation& image, CycleCounts& counts) {
    std::uint32_t visited = 1;
    std::vector<unsigned> lengths;
    for (unsigned point = 1; point < 32; ++point) {
        if (visited & (std::uint32_t{1} << point)) {
            continue;
        }
        unsigned length = 0;
        unsigned next = point;
        do {
            visited |= std::uint32_t{1} << next;
            ++length;
            next = image[next];
        } while (next != point);
        lengths.push_back(length);
    }
    std::sort(lengths.begin(), lengths.end());
    ++counts[lengths];
}

void count_bases(Permutation& image, unsigned width, std::uint32_t span, CycleCounts& counts) {
    if (width == 32) {
        count_cycles(image, counts);
        return;
    }
    for (unsigned column = 1; column < 32; ++column) {
        if (span & (std::uint32_t{1} << column)) {
            continue;
        }
        std::uint32_t next_span = span;
        for (unsigned index = 0; index < width; ++index) {
            const unsigned point = image[index] ^ column;
            image[index + width] = point;
            next_span |= std::uint32_t{1} << point;
        }
        count_bases(image, 2 * width, next_span, counts);
    }
}

int main() {
    CycleCounts counts;
    Permutation image{};
    count_bases(image, 1, 1, counts);
    std::uint64_t matrices = 0;
    std::array<std::uint64_t, 32> fixed{};
    for (const auto& [lengths, multiplicity] : counts) {
        matrices += multiplicity;
        // An invariant subset is the union of some cycles.
        std::array<std::uint64_t, 32> polynomial{1};
        for (const unsigned length : lengths) {
            for (int degree = 31; degree >= static_cast<int>(length); --degree) {
                polynomial[degree] += polynomial[degree - length];
            }
        }
        for (unsigned degree = 0; degree < fixed.size(); ++degree) {
            fixed[degree] += multiplicity * polynomial[degree];
        }
    }
    if (matrices != 31ULL * 30 * 28 * 24 * 16) {
        return 1;
    }
    std::cerr << "Enumerated " << matrices << " invertible linear maps.\n";
    for (unsigned degree = 0; degree < fixed.size(); ++degree) {
        if (fixed[degree] % matrices != 0) {
            return 1;
        }
        std::cout << degree << ' ' << fixed[degree] / matrices << '\n';
    }
}
