// Enumerate missing sets in F_2^r up to GL(r,2), then check their complements.
// g++ -std=c++17 -O3 -march=native binary_six_orbits.cpp -o binary_six_orbits
// binary_six_orbits R MAX_MISSING [DFS_NODES_PER_RESTART [RESTARTS]]
// Exit 0 means every requested layer was verified. An exhausted witness
// search stops the run and prints the missing set.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <deque>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

using Mask = std::uint64_t;
using Points = std::array<std::uint8_t, 64>;
using Labels = std::array<std::uint32_t, 64>;
using Columns = std::array<std::uint8_t, 6>;

static Mask bit(int x) { return Mask(1) << x; }
static int first(Mask s) { return __builtin_ctzll(s); }
static int size(Mask s) { return __builtin_popcountll(s); }
static int pop(Mask& s) { int x = first(s); s &= s - 1; return x; }

static Mask mix(Mask x) {
    x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27; x *= 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

struct Space {
    int rank, n;
    Mask all_points, nonzero;
    std::array<Mask, 64> positive{};
    Labels weight_hash{};

    explicit Space(int rank) : rank(rank), n(1 << rank) {
        all_points = n == 64 ? ~Mask(0) : bit(n) - 1;
        nonzero = all_points ^ 1;
        for (int h = 0; h < n; ++h) {
            for (int x = 0; x < n; ++x)
                if (__builtin_parity(unsigned(x & h))) positive[h] |= bit(x);
            weight_hash[h] = std::uint32_t(mix(h + 0x713da4dbULL));
        }
    }

    // A linear change of variables permutes the Walsh coefficients by the
    // original point map, since it permutes the hyperplanes by the dual map.
    // Arithmetic modulo 2^32 preserves this invariance.
    Mask fingerprint(Mask set, Labels& label) const {
        for (int h = 0; h < n; ++h) label[h] = weight_hash[size(set & positive[h])];
        for (int width = 1; width < n; width *= 2)
            for (int block = 0; block < n; block += 2 * width)
                for (int j = block; j < block + width; ++j) {
                    const auto a = label[j], b = label[j + width];
                    label[j] = a + b;
                    label[j + width] = a - b;
                }
        Mask total = 0, inside = 0;
        for (int x = 0; x < n; ++x) {
            const Mask key = mix(label[x]);
            total += key;
            if (set & bit(x)) inside += key;
        }
        return mix(total) ^ mix(inside + 0xb893ccc1ULL);
    }

    // Rebuild a proposed binary matrix from its standard-basis columns.
    // Equality of the image with the candidate and bijectivity are both tested.
    bool verifies_map(Mask source, Mask target, const Columns& cols) const {
        Points linear{};
        Mask images = 1, mapped = 0;
        for (int x = 1; x < n; ++x) {
            const int y = linear[x & (x - 1)] ^ cols[first(x)];
            if (y >= n || (images & bit(y))) return false;
            linear[x] = y;
            images |= bit(y);
            if (source & bit(x)) mapped |= bit(y);
        }
        return images == all_points && mapped == target;
    }
};

struct Parent {
    Mask missing = 0;
    Points order{};
};
struct Representative {
    Parent parent;
    Labels label{};
    Points span{};  // source points indexed in coordinates of the chosen basis
    int next = -1;
};

// Choose basis points with the fewest possible images, preferring points in
// the set on ties. All ambient vectors are available to complete a short span.
static void choose_basis(const Space& g, Representative& r) {
    Points frequency{};
    const Mask set = r.parent.missing;
    for (int x = 1; x < g.n; ++x)
        for (int y = 1; y < g.n; ++y)
            frequency[x] += r.label[x] == r.label[y] && !(((set >> x) ^ (set >> y)) & 1);
    Mask taken = 1;
    for (int width = 1; width < g.n; width *= 2) {
        int best = -1;
        for (Mask choices = g.nonzero & ~taken; choices;) {
            const int x = pop(choices);
            if (best < 0 || 2*frequency[x] - int((set >> x) & 1) <
                            2*frequency[best] - int((set >> best) & 1)) best = x;
        }
        for (int j = 0; j < width; ++j) {
            const int x = r.span[j] ^ best;
            r.span[width + j] = x;
            taken |= bit(x);
        }
    }
}

class Isomorphism {
    const Space& g;
    const Representative& source;
    Mask target;
    const Labels& label;
    std::array<Mask, 6> choices{};
    Points image_span{};

    bool extend(int level, Mask occupied) {
        const int width = 1 << level;
        if (width == g.n) {
            Columns columns{};
            for (int j = 1; j < g.n; ++j) {
                const int x = source.span[j];
                if ((x & (x-1)) == 0) columns[first(x)] = image_span[j];
            }
            if (!g.verifies_map(source.parent.missing, target, columns))
                throw std::logic_error("basis map failed independent verification");
            return true;
        }
        if (level >= 6) throw std::logic_error("basis depth exceeds six");
        for (Mask possible = choices[level] & ~occupied; possible;) {
            const int v = pop(possible);
            Mask added = 0;
            bool compatible = true;
            for (int j = 0; j < width; ++j) {
                const int x = source.span[width+j], y = image_span[j] ^ v;
                if (source.label[x] != label[y] ||
                    (((source.parent.missing >> x) ^ (target >> y)) & 1)) {
                    compatible = false;
                    break;
                }
                image_span[width+j] = y;
                added |= bit(y);
            }
            if (compatible && extend(level+1, occupied | added)) return true;
        }
        return false;
    }
public:
    Isomorphism(const Space& space, const Representative& rep, Mask set, const Labels& labels)
        : g(space), source(rep), target(set), label(labels) {}
    bool found() {
        for (int i = 0; i < g.rank; ++i) {
            const int x = source.span[1 << i];
            Mask pool = (source.parent.missing & bit(x)) ? target : (g.nonzero & ~target);
            while (pool) {
                const int y = pop(pool);
                if (source.label[x] == label[y]) choices[i] |= bit(y);
            }
            if (!choices[i]) return false;
        }
        return extend(0, 1);
    }
};

// Permute bit positions by y -> y XOR x (six possible butterfly swaps).
static Mask translated(Mask a, int x) {
    constexpr std::array<Mask,6> low = {0x5555555555555555ULL, 0x3333333333333333ULL,
        0x0f0f0f0f0f0f0f0fULL, 0x00ff00ff00ff00ffULL, 0x0000ffff0000ffffULL,
        0x00000000ffffffffULL};
    for (int i=0; i<6; ++i) if (x & (1 << i)) {
        const int s = 1 << i;
        a = ((a & low[i]) << s) | ((a >> s) & low[i]);
    }
    return a;
}

static bool valid_order(Mask set, const Points& order) {
    const int n = size(set);
    for (int i=0; i<n; ++i) {
        if (order[i] >= 64 || !(set & bit(order[i]))) return false;
        set ^= bit(order[i]);
    }
    for (int start=0; start<n; ++start) {
        int sum=0;
        for (int end=start; end<n; ++end) {
            sum ^= order[end];
            if (sum == 0 && (start != 0 || end+1 != n)) return false;
        }
    }
    return true;
}

static bool quick_order(const Points& order, int n) {
    Mask visited=1;
    int sum=0;
    for(int i=0; i<n; ++i) {
        sum ^= order[i];
        if ((visited & bit(sum)) && (sum != 0 || i+1 != n)) return false;
        visited |= bit(sum);
    }
    return true;
}

// The nonzero powers of a primitive field element give a full sequencing.
// Test the period and the resulting ordering directly in the given coordinates.
static Points full_order(const Space& g) {
    for (int modulus=g.n+1; modulus<2*g.n; modulus+=2) {
        Points order{};
        int x=1;
        Mask seen=0;
        for (int i=0; i<g.n-1 && !(seen & bit(x)); ++i) {
            order[i]=x;
            seen |= bit(x);
            x <<= 1;
            if (x & g.n) x ^= modulus;
        }
        if (seen == g.nonzero && valid_order(g.nonzero, order)) return order;
    }
    throw std::runtime_error("no full ordering found");
}

// Try all cuts after deleting one color from the known parent ordering.
static bool inherit_order(const Parent& parent, int removed, int length, Points& order) {
    Points shortened{};
    int count=0;
    for (int i=0; i<=length; ++i)
        if (parent.order[i] != removed) shortened[count++] = parent.order[i];
    if (count != length) throw std::logic_error("removed color missing in parent order");
    if (!length) return true;
    for (int start=0; start<length; ++start) {
        int j=start;
        for (int i=0; i<length; ++i) {
            order[i]=shortened[j];
            if (++j == length) j=0;
        }
        if (quick_order(order, length)) return true;
    }
    return false;
}

// Grow from both prescribed endpoints; a single remaining step must join them.
// The node cap is local to a restart. Exhaustion never certifies failure of A.
class OrderSearch {
    const Space& g;
    int length, nodes, left_size=0, right_size=0;
    Points left_steps{}, right_steps{};
    Mask seed;
    bool extend(Mask remaining, int left, int right, Mask used, int depth) {
        if (--nodes < 0) return false;
        if (!(remaining & (remaining-1))) {
            if (!remaining || first(remaining) != (left ^ right)) return false;
            left_steps[left_size++] = first(remaining);
            return true;
        }
        Mask from_left=remaining & ~translated(used,left);
        Mask from_right=remaining & ~translated(used,right);
        const bool grow_left=size(from_left)<=size(from_right);
        Mask allowed=grow_left ? from_left : from_right;
        // A deterministic XOR relabeling gives a different candidate order on each restart.
        const int salt=int(mix(seed + depth*67 + left*1031 + right) & (g.n-1));
        allowed=translated(allowed,salt);
        while (allowed && nodes>=0) {
            const int step=pop(allowed)^salt;
            if (grow_left) {
                left_steps[left_size++]=step;
                if (extend(remaining ^ bit(step), left^step, right, used|bit(left^step), depth+1))
                    return true;
                --left_size;
            } else {
                right_steps[right_size++]=step;
                if (extend(remaining ^ bit(step), left, right^step, used|bit(right^step), depth+1))
                    return true;
                --right_size;
            }
        }
        return false;
    }
public:
    OrderSearch(const Space& g, int n) : g(g), length(n), nodes(0), seed(0) {}
    bool find(Mask set, int cap, int restarts, Points& order) {
        int end=0;
        for (Mask s=set; s;) end ^= pop(s);
        for (int trial=0; trial<restarts; ++trial) {
            nodes=cap;
            left_size=right_size=0;
            seed=mix(set + 0x9e3779b97f4a7c15ULL * (trial+1));
            if (!extend(set,0,end,1|bit(end),0)) continue;
            if (left_size+right_size != length) throw std::logic_error("wrong path length");
            std::copy_n(left_steps.begin(),left_size,order.begin());
            std::reverse_copy(right_steps.begin(),right_steps.begin()+right_size,order.begin()+left_size);
            return true;
        }
        return false;
    }
};

static void run(const Space& g, int maximum, int nodes, int restarts) {
    std::deque<Parent> previous;
    previous.emplace_back();
    previous.front().order=full_order(g);
    Columns identity{};
    for (int i=0; i<g.rank; ++i) identity[i]=1 << i;
    std::cout << "rank missing complement orbits extensions maps inherited dfs seconds\n";
    std::cout << g.rank << " 0 " << g.n-1 << " 1 0 0 0 0 0\n" << std::flush;
    for (int k=1; k<=maximum; ++k) {
        const auto start=std::chrono::steady_clock::now();
        std::deque<Representative> reps;
        std::unordered_map<Mask,int> bucket;
        std::uint64_t expanded=0, maps=0, inherited=0, searched=0;
        for (const auto& parent : previous) {
            for (Mask available=g.nonzero & ~parent.missing; available;) {
                const int point=pop(available);
                const Mask source=parent.missing | bit(point);
                ++expanded;
                Labels label{};
                const Mask key=g.fingerprint(source,label);
                auto bucket_entry=bucket.try_emplace(key,-1).first;
                bool merged=false;
                for (int id=bucket_entry->second; id>=0; id=reps[id].next) {
                    const auto& r=reps[id];
                    if (source==r.parent.missing) {
                        if (!g.verifies_map(source,source,identity))
                            throw std::logic_error("identity verification failed");
                        merged=true;
                    } else {
                        merged=Isomorphism(g,r,source,label).found();
                    }
                    if (merged) break;
                }
                if (merged) { ++maps; continue; }
                reps.emplace_back();
                auto& r=reps.back();
                r.next=bucket_entry->second;
                bucket_entry->second=int(reps.size()-1);
                r.parent.missing=source;
                r.label=label;
                choose_basis(g,r);
                const Mask complement=g.nonzero ^ source;
                const int length=g.n-1-k;
                if (inherit_order(parent,point,length,r.parent.order)) {
                    ++inherited;
                } else {
                    OrderSearch search(g,length);
                    if (!search.find(complement,nodes,restarts,r.parent.order)) {
                        std::cerr << "Witness search exhausted. rank=" << g.rank << " missing=" << k
                                  << " missing_mask=0x" << std::hex << source << std::dec
                                  << " nodes/restart=" << nodes << " restarts=" << restarts << '\n';
                        throw std::runtime_error("incomplete layer");
                    }
                    ++searched;
                }
                if (!valid_order(complement,r.parent.order))
                    throw std::logic_error("independent proper-interval check failed");
            }
        }
        const auto expected=std::uint64_t(previous.size())*(g.n-k);
        if (expanded!=expected || expanded!=maps+reps.size() || inherited+searched!=reps.size())
            throw std::logic_error("incomplete extension coverage");
        previous.clear();
        for (const auto& r : reps) previous.push_back(r.parent);
        const double elapsed=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
        std::cout << g.rank << ' ' << k << ' ' << g.n-1-k << ' ' << reps.size() << ' '
                  << expanded << ' ' << maps << ' ' << inherited << ' ' << searched << ' '
                  << std::fixed << std::setprecision(3) << elapsed
                  << '\n' << std::flush;
    }
    std::cout << "PASS: all complements for missing sizes 0.." << maximum << '\n';
}

int main(int argc, char** argv) {
    try {
        if (argc!=3) throw std::runtime_error("usage: binary_six_orbits R MAX_MISSING");
        const int rank=std::stoi(argv[1]), maximum=std::stoi(argv[2]);
        if (rank<1 || rank>6 || maximum<0 || maximum>=(1<<rank))
            throw std::runtime_error("require 1<=R<=6 and 0<=MAX_MISSING<2^R");
        run(Space(rank),maximum,20000,256);
        return 0;
    } catch(const std::exception& e) {
        std::cerr << "STOP: " << e.what() << '\n';
        return 1;
    }
}
