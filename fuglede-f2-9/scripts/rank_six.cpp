// Exhaust the critical label models of a rank-six cubic moment in binary dimension nine.
#include "critical_weights.hpp"

void check_model(const std::array<int, 64>& gradient, const Integers& image, Census& census) {
    int s = std::countr_zero(static_cast<unsigned>(image.size()));
    int capacity = 8 >> s, dimension = 6 + s;
    std::array<int, 64> label{};
    Mask points = 0, required = single(0);
    for (int i = 0; i < 6; ++i) required |= single(1 << i);
    for (int x = 0; x < 64; ++x) {
        auto it = std::find(image.begin(), image.end(), gradient[x]);
        if (it != image.end()) {
            label[x] = x + 64 * static_cast<int>(it - image.begin());
            points |= single(x);
        }
    }
    bool changed = true;
    while (changed && capacity * std::popcount(points) >= 64) {
        changed = false;
        for (int a = 1; a < (1 << dimension); ++a) {
            Mask one = 0;
            for (Mask xs = points; xs; xs &= xs - 1) {
                int x = first_bit(xs);
                if (parity(a & label[x])) one |= single(x);
            }
            Mask zero = points ^ one;
            for (Mask half : {zero, one})
                if (half && capacity * std::popcount(half) < 8) {
                    points ^= half;
                    changed = true;
                }
        }
    }
    if (capacity * std::popcount(points) < 64 || (points & required) != required) return;
    Integers labels, basis_indices;
    for (Mask xs = points; xs; xs &= xs - 1) {
        int x = first_bit(xs);
        if (required & single(x)) basis_indices.push_back(static_cast<int>(labels.size()));
        labels.push_back(label[x]);
    }
    if (binary_rank(labels) != dimension) return;
    require(labels.size() <= 20, "Unexpected number of labels");
    int mandatory = 0;
    for (int i : basis_indices) mandatory |= 1 << i;
    Weights(labels, dimension, mandatory, census).run();
}

void run() {
    Integers terms;
    for (unsigned mask = 0; mask < 64; ++mask)
        if (std::popcount(mask) == 3) terms.push_back(static_cast<int>(mask));
    std::array<std::array<int, 20>, 5> swaps{};
    for (int i = 0; i < 5; ++i) for (int j = 0; j < 20; ++j) {
        int t = terms[j];
        if (((t >> i) ^ (t >> (i + 1))) & 1) t ^= 3 << i;
        swaps[i][j] = static_cast<int>(std::find(terms.begin(), terms.end(), t) - terms.begin());
    }
    Census census;
    require(census.spaces[0].size() == 1395 && census.spaces[1].size() == 11811,
            "Three-space enumeration");
    std::vector<bool> seen(1 << 20);
    for (int form = 1; form < (1 << 20); ++form) {
        if (seen[form]) continue;
        Integers orbit{form};
        seen[form] = true;
        for (std::size_t j = 0; j < orbit.size(); ++j) for (const auto& swap : swaps) {
            int next = 0;
            for (unsigned v = orbit[j]; v; v &= v - 1) next |= 1 << swap[std::countr_zero(v)];
            if (!seen[next]) { seen[next] = true; orbit.push_back(next); }
        }
        std::array<int, 64> gradient{};
        for (int x = 0; x < 64; ++x) {
            for (unsigned active = form; active; active &= active - 1) {
                int term = terms[std::countr_zero(active)];
                for (unsigned v = term; v; v &= v - 1) {
                    int unit = 1 << std::countr_zero(v);
                    if (((term ^ unit) & x) == (term ^ unit)) gradient[x] ^= unit;
                }
            }
        }
        int zero_rank = 0, rank_two = 0;
        for (int h = 0; h < 64; ++h) {
            Integers contraction;
            for (int i = 0; i < 6; ++i)
                contraction.push_back(gradient[h ^ (1 << i)] ^ gradient[h]);
            int rank = binary_rank(contraction);
            zero_rank += rank == 0;
            rank_two += rank == 2;
        }
        if (zero_rank != 1) continue;
        require(rank_two == 0 || rank_two == 7 || rank_two == 14, "Contraction distribution");
        ++census.form_types[rank_two];
        check_model(gradient, {0}, census);
        for (int a = 1; a < 64; ++a) {
            check_model(gradient, {0, a}, census);
            for (int b = a + 1; b < 64; ++b)
                if (b < (a ^ b)) check_model(gradient, {0, a, b, a ^ b}, census);
        }
    }
    require(census.form_types[0] == 268 && census.form_types[7] == 874 &&
            census.form_types[14] == 750, "Normalized form census");
    require(census.tested == 179075565 && census.flat == 12110281 && census.cut == 7043081 &&
            census.support == 159922164 && census.product == 39, "Weight census");
    std::cout << "Forms with 0, 7 and 14 contractions of rank two: 268, 874, 750.\n"
              << "Table 7. At least 15 members of X in an affine four-flat: " << census.flat << ".\n"
              << "Proper affine span or a four-point hyperplane section: " << census.cut << ".\n"
              << "A three-dimensional space in the support of the transform: " << census.support << ".\n"
              << "Uniform product of two four-point affine bases: " << census.product << ".\n"
              << "Total: " << census.tested << ".\n";
}

int main() {
    try { run(); }
    catch (const std::exception& e) { std::cerr << e.what() << '\n'; return 1; }
}
