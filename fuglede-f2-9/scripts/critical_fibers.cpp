// Check the critical fibers for the cubic corrections supplied by cubic_orbits.py.
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Mask = std::uint64_t;
using VectorTable = std::array<int, 512>;
using TruthTable = std::array<unsigned char, 64>;

void require(bool value, const char* message) {
    if (!value) throw std::runtime_error(message);
}

int dot(int x, int y) {
    return std::popcount(unsigned(x & y)) % 2;
}

struct Equations {
    std::array<Mask, 36> rows{};
    std::array<int, 36> values{};
    int rank = 0;

    void add(Mask row, int value) {
        while (row) {
            int j = std::bit_width(row) - 1;
            if (!rows[j]) {
                rows[j] = row;
                values[j] = value;
                ++rank;
                return;
            }
            row ^= rows[j];
            value ^= values[j];
        }
        require(value == 0, "Inconsistent alternating correction");
    }

    Mask particular() const {
        Mask answer = 0;
        for (int i = 0; i < 36; ++i)
            if (rows[i] && (std::popcount(rows[i] & answer) % 2 != values[i]))
                answer |= Mask(1) << i;
        return answer;
    }
};

struct RadicalVector {
    int vector;
    Mask equation;
};

struct Cubic {
    VectorTable truth{}, gradient{}, weight{};
    std::array<std::vector<RadicalVector>, 512> radical;
    std::array<std::array<int, 9>, 9> coordinate{};

    explicit Cubic(const std::vector<int>& monomials) {
        int index = 0;
        for (int i = 0; i < 9; ++i)
            for (int j = i + 1; j < 9; ++j)
                coordinate[i][j] = index++;
        for (int x = 0; x < 512; ++x)
            for (int term : monomials)
                truth[x] ^= (x & term) == term;
        for (int x = 0; x < 512; ++x)
            for (int i = 0; i < 9; ++i)
                gradient[x] |= (truth[x] ^ truth[x ^ (1 << i)]) << i;
        for (int h = 0; h < 512; ++h) {
            for (int d = 1; d < 512; ++d) {
                if (gradient[h] ^ gradient[d] ^ gradient[h ^ d]) continue;
                Mask equation = 0;
                for (int i = 0; i < 9; ++i)
                    for (int j = i + 1; j < 9; ++j) {
                        int coefficient = ((h >> i & d >> j) ^ (h >> j & d >> i)) & 1;
                        equation |= Mask(coefficient) << coordinate[i][j];
                    }
                radical[h].push_back({d, equation});
            }
            unsigned size = static_cast<unsigned>(radical[h].size() + 1);
            require(std::has_single_bit(size), "Radical cardinality");
            int rank = 9 - std::countr_zero(size);
            weight[h] = 16 >> (rank / 2);
        }
    }

    void check(const TruthTable& table) const {
        VectorTable q{}, difference{}, initial{};
        int slack = -1024;
        for (int x = 0; x < 512; ++x) {
            q[x] = (table[x / 8] >> (x % 8)) & 1;
            difference[x] = q[x] ^ truth[x];
            if (!q[x]) slack += weight[x];
        }
        require(slack == 24, "Weighted slack");
        std::array<int, 9> upper{};
        for (int i = 0; i < 9; ++i) {
            int a = 1 << i;
            upper[i] = difference[a] << i;
            for (int j = i + 1; j < 9; ++j) {
                int b = 1 << j;
                upper[i] |= (difference[a ^ b] ^ difference[a] ^ difference[b]) << j;
            }
        }
        for (int x = 0; x < 512; ++x) {
            initial[x] = gradient[x];
            for (int i = 0; i < 9; ++i) initial[x] ^= dot(upper[i], x) << i;
            require(dot(x, initial[x]) == q[x], "Quadratic correction");
        }
        std::array<bool, 512> dead{};
        int loss = 0, count = 0;
        for (int h = 1; h < 512; ++h) {
            if (q[h]) continue;
            int conflicts = 0;
            for (auto [d, equation] : radical[h])
                if (!q[d] && q[h ^ d]) conflicts += weight[d];
            if (conflicts > slack) {
                require(weight[h] == 8, "Rank of a forced direction");
                dead[h] = true;
                loss += weight[h];
                ++count;
            }
        }
        require(loss == slack && count == 3, "All remaining zero directions are live");
        Equations system;
        for (int h = 1; h < 512; ++h)
            if (!q[h] && !dead[h])
                for (auto [d, equation] : radical[h]) system.add(equation, dot(h, initial[d]));
        require(system.rank == 27, "Nine-dimensional translation ambiguity");
        Mask solution = system.particular();
        std::array<int, 9> alternating{};
        for (int i = 0; i < 9; ++i)
            for (int j = i + 1; j < 9; ++j)
                if ((solution >> coordinate[i][j]) & 1) {
                    alternating[i] |= 1 << j;
                    alternating[j] |= 1 << i;
                }
        std::array<std::vector<int>, 512> fibers;
        for (int x = 0; x < 512; ++x) {
            int y = initial[x];
            for (int i = 0; i < 9; ++i) y ^= dot(alternating[i], x) << i;
            fibers[y].push_back(x);
        }
        int large = 0;
        for (const auto& fiber : fibers) {
            if (fiber.size() < 64) continue;
            ++large;
            require(fiber.size() == 64, "Oversize critical fiber");
            bool excluded = false;
            for (int u = 1; u < 512 && !excluded; ++u) {
                int points = 0;
                for (int x : fiber) points += dot(x, u);
                excluded = points % 4 != 0;
            }
            require(excluded, "Doubly even critical fiber");
        }
        require(large == 1, "Unique 64-point fiber");
    }
};

int main(int argc, char** argv) {
    require(argc > 2, "Expected a binary file of truth tables and cubic monomial masks");
    std::ifstream input(argv[1], std::ios::binary);
    require(bool(input), "Cannot open truth tables");
    std::vector<int> terms;
    for (int i = 2; i < argc; ++i) terms.push_back(std::stoi(argv[i]));
    Cubic cubic(terms);
    TruthTable table{};
    int count = 0;
    while (input.read(reinterpret_cast<char*>(table.data()), table.size())) {
        cubic.check(table);
        ++count;
    }
    require(input.eof() && input.gcount() == 0 && count == 1536, "Truth-table count");
    std::cout << count << " corrections, each with one 64-point fiber violating divisibility.\n";
}
