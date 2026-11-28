// Enumerate one-coordinate extensions of a seven-dimensional triply even point set.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <unordered_map>
#include <vector>

using Word = std::uint64_t;
using Values = std::array<int, 128>;

namespace {
void check(bool ok, const char* message) {
    if (!ok) throw std::runtime_error(message);
}

void transform(Values& values) {
    for (int step = 1; step < 128; step *= 2) {
        for (int start = 0; start < 128; start += 2 * step) {
            for (int i = start; i < start + step; ++i) {
                int a = values[i], b = values[i + step];
                values[i] = a + b;
                values[i + step] = a - b;
            }
        }
    }
}

struct Core {
    std::array<int, 64> point{};
    std::array<Word, 8> affine{};
    std::vector<Word> free_words;
    std::vector<std::array<int, 64>> generators;
    std::vector<std::array<int, 2>> planes;
    std::array<std::vector<Word>, 128> pairs;
    std::array<Word, 64> pivots{};

    void read() {
        int free_dimension, generator_count;
        std::cin >> free_dimension >> generator_count;
        check(0 < free_dimension && free_dimension < 32 && generator_count >= 0, "Input dimensions");
        free_words.resize(free_dimension);
        generators.resize(generator_count);
        for (auto& x : point) std::cin >> x;
        for (auto& x : affine) std::cin >> x;
        for (auto& x : free_words) std::cin >> x;
        for (auto& perm : generators) for (int& i : perm) std::cin >> i;
        check(bool(std::cin), "Incomplete input");
        for (Word x : affine) {
            while (x) {
                int j = std::bit_width(x) - 1;
                if (!pivots[j]) { pivots[j] = x; break; }
                x ^= pivots[j];
            }
        }
        Values even{};
        for (int i = 0; i < 64; ++i) {
            int x = point[i];
            check(0 <= x && x < 128 && !even[x], "Invalid seven-bit point list");
            even[x] = 1;
            for (int j = 0; j < i; ++j)
                pairs[x ^ point[j]].push_back((Word{1} << i) | (Word{1} << j));
        }
        for (int a = 1; a < 128; ++a) check(!pairs[a].empty(), "The image already has an antiperiod");
        transform(even);
        for (int a = 1; a < 128; ++a) for (int b = a + 1; b < 128; ++b) {
            if (b < (a ^ b) && even[a] && even[b] && even[a ^ b]) planes.push_back({a, b});
        }
    }

    Word normalize(Word x) const {
        for (int j = 63; j >= 0; --j)
            if (x >> j & 1) x ^= pivots[j];
        return x;
    }

    bool triply_even(Word word) const {
        if (std::popcount(word) % 8) return false;
        for (int i = 1; i < 8; ++i)
            if (std::popcount(word & affine[i]) % 4) return false;
        return true;
    }

    bool fourier_space(Word word) const {
        Values odd{};
        for (int i = 0; i < 64; ++i) odd[point[i]] = 1 - 2 * int(word >> i & 1);
        transform(odd);
        for (auto [a, b] : planes) {
            for (int x = 0; x < 128; ++x) {
                if (x < std::min({x ^ a, x ^ b, x ^ a ^ b}) &&
                    odd[x] && odd[x ^ a] && odd[x ^ b] && odd[x ^ a ^ b]) return true;
            }
        }
        return false;
    }

    bool gap_plane(Word word) const {
        // A nonvertical shift is missing precisely when all pairs above its base shift
        // have the other output difference. Every nonzero base shift has at least one pair.
        Values missing;
        missing.fill(-1);
        std::vector<int> directions;
        for (int a = 1; a < 128; ++a) {
            int value = std::popcount(word & pairs[a].front()) % 2;
            if (std::all_of(pairs[a].begin(), pairs[a].end(), [&](Word pair) {
                    return std::popcount(word & pair) % 2 == value;
                })) {
                missing[a] = value ^ 1;
                directions.push_back(a);
            }
        }
        for (int a : directions) for (int b : directions)
            if (a < b && missing[a ^ b] == (missing[a] ^ missing[b])) return true;
        return false;
    }
};

struct Census {
    std::uint64_t valid = 0, fourier = 0, tiling = 0;
    std::vector<Word> unresolved;
};

Census enumerate(const Core& core) {
    Census counts;
    Word word = 0;
    const std::uint32_t end = std::uint32_t{1} << core.free_words.size();
    for (std::uint32_t j = 0; j < end; ++j) {
        if (j) word ^= core.free_words[std::countr_zero(j)];
        if (!core.triply_even(word)) continue;
        ++counts.valid;
        if (core.fourier_space(word)) ++counts.fourier;
        else if (core.gap_plane(word)) ++counts.tiling;
        else counts.unresolved.push_back(core.normalize(word));
    }
    return counts;
}

using PermutationTable = std::array<std::array<Word, 256>, 8>;

std::vector<PermutationTable> action(const Core& core) {
    std::vector<PermutationTable> tables(core.generators.size());
    for (std::size_t i = 0; i < tables.size(); ++i) {
        const auto& perm = core.generators[i];
        for (int chunk = 0; chunk < 8; ++chunk) {
            auto& table = tables[i][chunk];
            for (unsigned value = 1; value < 256; ++value) {
                int bit = 8 * chunk + std::countr_zero(value);
                check(0 <= perm[bit] && perm[bit] < 64, "Invalid column index");
                table[value] = table[value & (value - 1)] ^ (Word{1} << perm[bit]);
            }
        }
    }
    return tables;
}

void print_orbits(const Core& core, const Census& counts) {
    const auto& words = counts.unresolved;
    std::unordered_map<Word, std::size_t> index;
    for (std::size_t i = 0; i < words.size(); ++i)
        check(index.emplace(words[i], i).second, "Repeated affine coset");
    const auto tables = action(core);
    std::vector<bool> seen(words.size());
    for (std::size_t start = 0; start < words.size(); ++start) {
        if (seen[start]) continue;
        std::vector<std::size_t> orbit{start};
        seen[start] = true;
        Word minimum = words[start];
        for (std::size_t i = 0; i < orbit.size(); ++i) {
            Word x = words[orbit[i]];
            minimum = std::min(minimum, x);
            for (const auto& table : tables) {
                Word y = 0;
                for (int k = 0; k < 8; ++k) y ^= table[k][(x >> (8 * k)) & 255];
                auto it = index.find(core.normalize(y));
                check(it != index.end(), "An affine image is outside the checked list");
                if (!seen[it->second]) {
                    seen[it->second] = true;
                    orbit.push_back(it->second);
                }
            }
        }
        std::cout << minimum << " " << orbit.size() << "\n";
    }
}
}

int main() {
    try {
        Core core;
        core.read();
        const auto counts = enumerate(core);
        std::cout << counts.valid << " " << counts.fourier << " " << counts.tiling
                  << " " << counts.unresolved.size() << "\n";
        print_orbits(core, counts);
    } catch (const std::exception& ex) {
        std::cerr << ex.what() << "\n";
        return 1;
    }
}
