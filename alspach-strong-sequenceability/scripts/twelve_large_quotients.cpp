// Check every generating multiset of twelve labels in C_37, C_41 and C_43.
// Distinct projected labels use the prime-order theorem. The other certificates
// give a strong path on the nonzero labels or a nonzero integer height
// on the labels that annihilates all proper zero subset sums.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

constexpr int length = 12;
using Row = std::array<int, length>;
using Wide = std::int64_t;
using Mask = std::uint64_t;
constexpr int rank_prime = 1000000007;

static std::string format_labels(const Row& x, int label_count) {
    std::ostringstream out;
    for (int i = 0; i < label_count; ++i) {
        if (i)
            out << ',';
        out << x[i];
    }
    return out.str();
}
static Wide binomial(int n, int k) {
    Wide x = 1;
    for (int i = 1; i <= k; ++i)
        x = x * (n - i + 1) / i;
    return x;
}
static int totient(int n) {
    int count = 0;
    for (int i = 1; i <= n; ++i)
        count += std::gcd(i, n) == 1;
    return count;
}
static int modular_inverse(int a, int p) {
    Wide x = 1, b = a;
    for (int k = p - 2; k; k /= 2, b = b * b % p)
        if (k & 1)
            x = x * b % p;
    return static_cast<int>(x);
}
static Wide minor_determinant(const std::array<Row, length>& rows, const Row& cols, int n, int omit) {
    // A t-column count minor is at most t^(t/2) times the product of its
    // column bounds. Their sum is at most 12, so their product is at most
    // 2^(12-t), and the minor is at most 12^6. Bareiss forms differences of
    // two products of such minors, safely inside signed 64-bit arithmetic.
    if (!n)
        return 1;
    std::array<std::array<Wide, length>, length> a{};
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j)
            a[i][j] = rows[i][cols[j + (j >= omit)]];
    Wide last = 1, sign = 1;
    for (int j = 0; j < n - 1; ++j) {
        int pick = j;
        while (pick < n && !a[pick][j])
            ++pick;
        if (pick == n)
            return 0;
        if (pick != j) {
            std::swap(a[j], a[pick]);
            sign = -sign;
        }
        for (int i = j + 1; i < n; ++i)
            for (int k = j + 1; k < n; ++k)
                a[i][k] = (a[j][j] * a[i][k] - a[i][j] * a[j][k]) / last;
        last = a[j][j];
    }
    return sign * a[n - 1][n - 1];
}

struct PrimeQuotient {
    int p;
    std::array<int, 64> inv{};
    std::array<std::array<unsigned char, 64>, 64> add{}, mul{};
    explicit PrimeQuotient(int prime) : p(prime) {
        for (int a = 0; a < p; ++a) {
            if (a)
                inv[a] = modular_inverse(a, p);
            for (int b = 0; b < p; ++b) {
                add[a][b] = (a + b) % p;
                mul[a][b] = (a * b) % p;
            }
        }
    }
};

struct Totals {
    Wide representatives = 0, weight = 0;
    Wide distinct = 0, path = 0, insertion = 0, height = 0, open = 0;

    void add(const Totals& other) {
        representatives += other.representatives;
        weight += other.weight;
        distinct += other.distinct;
        path += other.path;
        insertion += other.insertion;
        height += other.height;
        open += other.open;
    }
};

struct ProfileLayer {
    const PrimeQuotient& group;
    const int label_count, zero_count;
    Row multiplicity{}, residue{};
    std::vector<Row> subset_counts;
    Totals tally;
    ProfileLayer(const PrimeQuotient& quotient, int zero_labels, const std::vector<int>& parts)
        : group(quotient), label_count(static_cast<int>(parts.size())), zero_count(zero_labels) {
        std::copy(parts.begin(), parts.end(), multiplicity.begin());
        Row row{};
        auto fill = [&](auto&& self, int i, int sum) -> void {
            if (i == label_count) {
                // A zero coordinate has height zero. A full nonzero count vector
                // can occur in a proper subset exactly when the zero fiber is present.
                if (sum > 0 && sum < length)
                    subset_counts.push_back(row);
                return;
            }
            for (row[i] = 0; row[i] <= multiplicity[i]; ++row[i])
                self(self, i + 1, sum + row[i]);
        };
        fill(fill, 0, 0);
    }

    // A scalar of order d permutes the nonzero residues in cycles of length d.
    // Each multiplicity class must select whole cycles.
    Wide fixed_profile_count(int order) const {
        std::array<int, length + 1> frequency{};
        for (int i = 0; i < label_count; ++i)
            ++frequency[multiplicity[i]];
        int cycles = (group.p - 1) / order;
        Wide result = 1;
        for (int f : frequency) {
            if (f % order)
                return 0;
            result *= binomial(cycles, f / order);
            cycles -= f / order;
        }
        return result;
    }

    // Normalize a member of the largest multiplicity class to 1. Return zero
    // if another normalization is lexicographically smaller; otherwise count
    // the scalars fixing all the classes.
    int canonical_stabilizer(int labels) const {
        int stabilizer_size = 1;
        for (int j = 1; j < labels && multiplicity[j] == multiplicity[0]; ++j) {
            int scale = group.inv[residue[j]];
            bool unequal = false;
            for (int first = 0; first < labels && !unequal;) {
                int last = first;
                Row transformed{};
                do {
                    transformed[last] = group.mul[scale][residue[last]];
                    ++last;
                } while (last < labels && multiplicity[last] == multiplicity[first]);
                std::sort(transformed.begin() + first, transformed.begin() + last);
                for (int k = first; k < last; ++k) {
                    if (transformed[k] < residue[k])
                        return 0;
                    if (transformed[k] > residue[k]) {
                        unequal = true;
                        break;
                    }
                }
                first = last;
            }
            if (!unequal)
                ++stabilizer_size;
        }
        return stabilizer_size;
    }

    enum class Path { found, exhausted, limit };
    // A successful search returns a certificate. A short search reaching its
    // budget passes the profile to the next proof.
    Path find_path(const Row& counts, int n, Wide budget, Row* result_word = nullptr) const {
        int total = 0;
        for (int i = 0; i < label_count; ++i)
            total += counts[i] * residue[i];
        total %= group.p;
        Row left = counts;
        std::array<unsigned char, length> word{};
        Wide nodes = 0;
        auto dfs = [&](auto&& self, int depth, int at, Mask seen) -> bool {
            if (depth == n)
                return true;
            if (nodes >= budget)
                return false;
            ++nodes;
            // Any cyclic solution with total zero can be rotated to begin with the first label.
            int choices = (!depth && !total) ? 1 : label_count;
            for (int i = 0; i < choices; ++i)
                if (left[i]) {
                    int next = group.add[at][residue[i]];
                    Mask bit = Mask(1) << next;
                    if (depth + 1 < n && (next == total || (seen & bit)))
                        continue;
                    if (depth + 1 == n && next != 0 && (seen & bit))
                        continue;
                    --left[i];
                    word[depth] = i;
                    if (self(self, depth + 1, next, seen | bit))
                        return true;
                    ++left[i];
                    if (nodes >= budget)
                        break;
                }
            return false;
        };
        if (!dfs(dfs, 0, 0, 1))
            return nodes >= budget ? Path::limit : Path::exhausted;
        // Replay backwards with actual residues instead of the search addition table.
        Row replay{};
        int at = 0;
        Mask seen = 1;
        for (int j = n - 1; j >= 0; --j) {
            int i = word[j];
            ++replay[i];
            at += residue[i];
            if (at >= group.p)
                at -= group.p;
            Mask bit = Mask(1) << at;
            if ((seen & bit) && !(j == 0 && at == 0))
                throw std::logic_error("invalid projected order");
            seen |= bit;
        }
        if (replay != counts || at != total)
            throw std::logic_error("projected counts or total");
        if (result_word)
            for (int i = 0; i < n; ++i)
                (*result_word)[i] = residue[word[i]];
        return Path::found;
    }

    bool integer_height() const {
        std::array<Row, length> independent{}, echelon{};
        Row pivot_columns{};
        int rank = 0;
        for (const auto& row : subset_counts) {
            int sum = 0;
            for (int j = 0; j < label_count; ++j)
                sum += row[j] * residue[j];
            if (sum % group.p)
                continue;
            Row reduced = row;
            for (int j = 0; j < label_count; ++j)
                if (reduced[j]) {
                    if (!echelon[j][j]) {
                        int scale = modular_inverse(reduced[j], rank_prime);
                        for (int k = j; k < label_count; ++k)
                            echelon[j][k] = Wide(reduced[k]) * scale % rank_prime;
                        independent[rank] = row;
                        pivot_columns[rank++] = j;
                        break;
                    }
                    int factor = reduced[j];
                    for (int k = j; k < label_count; ++k)
                        reduced[k] =
                            (reduced[k] + Wide(rank_prime - factor) * echelon[j][k]) % rank_prime;
                }
            // Modular independence already proves rational independence.
            if (rank == label_count)
                return false;
        }
        int free_column = 0;
        while (free_column < label_count && echelon[free_column][free_column])
            ++free_column;
        if (free_column == label_count)
            throw std::logic_error("missing free column");
        pivot_columns[rank] = free_column;
        std::array<Wide, length> h{};
        for (int i = 0; i <= rank; ++i)
            h[pivot_columns[i]] =
                (i % 2 ? -1 : 1) * minor_determinant(independent, pivot_columns, rank, i);
        if (!h[free_column])
            throw std::logic_error("all height cofactors vanished");
        // This direct integer check, rather than the modular rank, certifies deficiency.
        for (const auto& row : subset_counts) {
            Wide dot = 0;
            int sum = 0;
            for (int i = 0; i < label_count; ++i) {
                dot += h[i] * row[i];
                sum += row[i] * residue[i];
            }
            if (sum % group.p == 0 && dot)
                throw std::logic_error("height did not lift");
        }
        return true;
    }

    void verify_profile(int stabilizer_size) {
        ++tally.representatives;
        if ((group.p - 1) % stabilizer_size)
            throw std::logic_error("invalid stabilizer size");
        tally.weight += (group.p - 1) / stabilizer_size;
        Path trial = find_path(multiplicity, length - zero_count, 2048);
        if (trial == Path::found) {
            ++tally.path;
            return;
        }
        if (integer_height()) {
            ++tally.height;
            return;
        }
        if (trial == Path::limit &&
            find_path(multiplicity, length - zero_count, 2000000000) == Path::found) {
            ++tally.path;
            return;
        }
        // A distinct-prefix tree on n<=12 positions has fewer than
        // sum_{j=0}^12 12!/(12-j)! < 1.31 billion nodes, even without pruning.
        ++tally.open;
        std::cerr << "OPEN p=" << group.p << " zero=" << zero_count
                  << " mult=" << format_labels(multiplicity, label_count)
                  << " values=" << format_labels(residue, label_count) << '\n';
    }

    // All as-yet unused choices for the final singleton are tested together.
    // Inserting x at a gap preserves simplicity within each of the two pieces.
    // Only a pair of old vertices i<=gap<=j can collide, forbidding x=p_i-p_j,
    // and i=0,j=n is the permitted equality of the new global endpoints.
    Mask insertions(Mask candidates) const {
        if (!candidates)
            return 0;
        Row prefix_counts = multiplicity, word{};
        prefix_counts[label_count - 1] = 0;
        int n = length - zero_count - 1;
        if (find_path(prefix_counts, n, 256, &word) != Path::found)
            return 0;
        const int p = group.p;
        const Mask all = (Mask(1) << p) - 1;
        std::array<int, length + 1> prefix{};
        std::array<Mask, length + 1> left{}, negative_right{};
        left[0] = 1;
        for (int i = 1; i <= n; ++i) {
            prefix[i] = group.add[prefix[i - 1]][word[i - 1]];
            left[i] = left[i - 1] | (Mask(1) << prefix[i]);
        }
        for (int i = n; i >= 0; --i)
            negative_right[i] =
                (i == n ? 0 : negative_right[i + 1]) | (Mask(1) << ((p - prefix[i]) % p));
        auto translate = [&](Mask mask, int delta) {
            return ((mask << delta) | (mask >> (p - delta))) & all;
        };
        Mask covered = 0;
        for (int trial = 0; trial <= n && covered != candidates; ++trial) {
            // Try the two cheap endpoint insertions before the interior gaps.
            int gap = trial == 0 ? n : trial - 1;
            if (!prefix[n] && (gap == 0 || gap == n))
                continue;
            Mask bad = 0;
            for (int j = gap; j <= n; ++j) {
                Mask source = j == n ? left[gap] & ~Mask(1) : left[gap];
                bad |= translate(source, (p - prefix[j]) % p);
            }
            Mask newly = candidates & ~(bad | covered);
            if (!newly)
                continue;
            // Replay by the left endpoint, using negated right-hand vertices.
            Mask blocked = 0;
            for (int i = 0; i <= gap; ++i) {
                Mask targets = negative_right[gap];
                if (!i)
                    targets &= ~(Mask(1) << ((p - prefix[n]) % p));
                blocked |= translate(targets, prefix[i]);
            }
            if (bad != blocked)
                throw std::logic_error("insertion replay failed");
            covered |= newly;
        }
        return covered;
    }

    bool determinant_gives_height() const {
        // A full-rank matrix of zero counts has determinant divisible by p.
        // Multilinearity on the column boxes bounds it by product(d_i)*D_r.
        // Bordering a binary matrix gives 4^r * D_r^2 <= (r+1)^(r+1).
        Wide power_bound = 1, product = 1, border = Wide(1) << (2 * label_count);
        for (int i = 0; i <= label_count; ++i)
            power_bound *= label_count + 1;
        for (int i = 0; i < label_count; ++i)
            product *= multiplicity[i];
        int integer_bound = 0;
        while (Wide(integer_bound + 1) * (integer_bound + 1) <= power_bound / border)
            ++integer_bound;
        return product * integer_bound < group.p;
    }

    void enumerate_profiles() {
        residue[0] = 1;
        int repeated_labels = 0;
        while (repeated_labels < label_count && multiplicity[repeated_labels] > 1)
            ++repeated_labels;
        auto generate = [&](auto&& self, int i, Mask used, bool trivial_stabilizer) -> void {
            if (i == repeated_labels && !trivial_stabilizer) {
                // A smaller prefix of repeated labels cannot become canonical after adding singletons.
                int h = canonical_stabilizer(repeated_labels);
                if (!h)
                    return;
                trivial_stabilizer = h == 1;
            }
            if (i == label_count) {
                int h = trivial_stabilizer ? 1 : canonical_stabilizer(label_count);
                if (h)
                    verify_profile(h);
                return;
            }
            int first = multiplicity[i] == multiplicity[i - 1] ? residue[i - 1] + 1 : 1;
            if (i == label_count - 1 && multiplicity[i] == 1 && trivial_stabilizer) {
                Mask candidates = ((Mask(1) << group.p) - (Mask(1) << first)) & ~used;
                Mask good = insertions(candidates);
                int count = __builtin_popcountll(good);
                tally.insertion += count;
                tally.representatives += count;
                tally.weight += Wide(count) * (group.p - 1);
                for (Mask rest = candidates & ~good; rest; rest &= rest - 1) {
                    residue[i] = __builtin_ctzll(rest);
                    verify_profile(1);
                }
                return;
            }
            for (int a = first; a < group.p; ++a)
                if (!(used & (Mask(1) << a))) {
                    residue[i] = a;
                    self(self, i + 1, used | (Mask(1) << a), trivial_stabilizer);
                }
        };
        generate(generate, 1, Mask(1) << 1, false);
    }

    Totals run() {
        Wide burnside = 0;
        for (int d = 1; d < group.p; ++d)
            if ((group.p - 1) % d == 0)
                burnside += totient(d) * fixed_profile_count(d);
        if (burnside % (group.p - 1))
            throw std::logic_error("nonintegral orbit count");
        // The nonzero quotient steps in this layer form a set of size at most twelve.
        bool distinct_layer = multiplicity[0] == 1;
        bool height_layer = !distinct_layer && determinant_gives_height();
        if (distinct_layer || height_layer) {
            tally.representatives = burnside / (group.p - 1);
            tally.weight = fixed_profile_count(1);
            if (distinct_layer)
                tally.distinct = tally.representatives;
            else
                tally.height = tally.representatives;
        } else {
            enumerate_profiles();
        }
        if (tally.weight != fixed_profile_count(1) ||
            tally.representatives * (group.p - 1) != burnside ||
            tally.path + tally.height + tally.open + tally.insertion + tally.distinct !=
                tally.representatives)
            throw std::logic_error("orbit coverage mismatch");
        return tally;
    }
};

// Enumerate the integer partitions of the number of nonzero steps. The number
// of partitions for each sum is checked independently by the coin-change recurrence.
static bool verify_prime(int prime) {
    PrimeQuotient quotient(prime);
    std::array<int, length + 1> partition_count{};
    partition_count[0] = 1;
    for (int part = 1; part <= length; ++part)
        for (int sum = part; sum <= length; ++sum)
            partition_count[sum] += partition_count[sum - part];

    Totals total;
    int layers = 0;
    for (int nonzero = 1; nonzero <= length; ++nonzero) {
        int first_layer = layers;
        Wide first_weight = total.weight;
        std::vector<int> parts;
        auto visit = [&](auto&& self, int remaining, int largest) -> void {
            if (!remaining) {
                total.add(ProfileLayer(quotient, length - nonzero, parts).run());
                ++layers;
                return;
            }
            for (int part = std::min(remaining, largest); part >= 1; --part) {
                parts.push_back(part);
                self(self, remaining - part, part);
                parts.pop_back();
            }
        };
        visit(visit, nonzero, nonzero);
        if (layers - first_layer != partition_count[nonzero] ||
            total.weight - first_weight != binomial(prime + nonzero - 2, nonzero))
            throw std::logic_error("incomplete multiplicity layers");
    }
    if (layers != 271 || total.weight != binomial(prime + length - 1, length) - 1)
        throw std::logic_error("incomplete generating profile coverage");
    std::cout << "COVERED p=" << prime << " layers=" << layers
              << " representatives=" << total.representatives << " weight=" << total.weight
              << " distinct=" << total.distinct << " path=" << total.path
              << " insertion=" << total.insertion << " height=" << total.height
              << " open=" << total.open << std::endl;
    return total.open == 0;
}

int main() {
    try {
        for (int prime : {37, 41, 43})
            if (!verify_prime(prime))
                return 1;
    } catch (const std::exception& error) {
        std::cerr << "ERROR " << error.what() << '\n';
        return 1;
    }
    return 0;
}
