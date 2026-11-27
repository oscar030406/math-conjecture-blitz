// Strong orders in F3^3 for the projected fiber profiles of sets in F3^4.
// Build: g++ -std=c++17 -O3 -march=native ternary_orders.cpp -o ternary_orders
// Run: ternary_orders 10 22
// Point labels use three base-three digits, least significant coordinate first.
#include <array>
#include <cstdint>
#include <iostream>
#include <random>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace ternary {
using Mask = std::uint32_t;
using Count = unsigned __int128;
constexpr Mask bit(int v) { return Mask{1} << v; }
int size(Mask m) { return __builtin_popcount(m); }
int first(Mask m) { return __builtin_ctz(m); }
int pairs(int m) { return m * (m-1) / 2; }
std::string decimal(Count n) {
    std::string s;
    do { s.push_back(char('0' + n%10)); n /= 10; } while (n);
    return std::string(s.rbegin(), s.rend());
}

std::array<std::array<int,27>,27> plus{};
std::array<int,27> minus{};
int total(Mask C) {
    int sum = 0;
    for (; C; C &= C-1) sum = plus[sum][first(C)];
    return sum;
}
void init_field() {
    for (int a=0; a<27; ++a) for (int b=0; b<27; ++b) {
        for (int unit : {1,3,9}) plus[a][b] += ((a/unit + b/unit) % 3) * unit;
    }
    for (int a=0; a<27; ++a) minus[a] = plus[a][a];
}

struct LinearMap {
    // Three bytes and three remaining bits encode the ordinary 27-point mask.
    std::array<std::array<Mask,256>,3> low{};
    std::array<Mask,8> high{};
    Mask operator()(Mask m) const {
        return low[0][m & 255] | low[1][(m >> 8) & 255] |
               low[2][(m >> 16) & 255] | high[m >> 24];
    }
};
std::vector<LinearMap> linear_group() {
    std::vector<LinearMap> result;
    result.reserve(26*24*18);
    for (int a=1; a<27; ++a) for (int b=1; b<27; ++b) {
        if (b == a || b == minus[a]) continue;
        Mask plane = 0;
        for (int u : {0,a,minus[a]}) for (int v : {0,b,minus[b]}) plane |= bit(plus[u][v]);
        for (int c=1; c<27; ++c) if (!(plane & bit(c))) {
            std::array<int,27> image{};
            for (int v=1; v<27; ++v) {
                int unit = v % 3 ? 1 : (v % 9 ? 3 : 9);
                int column = unit == 1 ? a : (unit == 3 ? b : c);
                image[v] = plus[image[v-unit]][column];
            }
            auto& g = result.emplace_back();
            for (int j=0; j<3; ++j) for (Mask m=1; m<256; ++m)
                g.low[j][m] = g.low[j][m & (m-1)] | bit(image[8*j+first(m)]);
            for (Mask m=1; m<8; ++m) g.high[m] = g.high[m & (m-1)] | bit(image[24+first(m)]);
        }
    }
    if (result.size() != 26*24*18) throw std::logic_error("wrong GL(3,3) order");
    return result;
}

struct Weights { Count profiles = 0, subsets = 0; };
using Totals = std::array<std::array<std::array<Weights,3>,6>,23>;
constexpr int choose3[4] = {1,3,3,1};
Totals independent_counts(int nmin, int nmax) {
    // Independent generating function over the 26 individual fibers. No compression
    // rule or linear transformation enters this count.
    using Layer = std::array<std::array<std::array<Weights,27>,6>,23>;
    Layer table{};
    table[0][0][0] = {1,1};
    for (int point=1; point<27; ++point) {
        Layer next{};
        for (int n=0; n<=nmax; ++n) for (int t=0; t<=5; ++t) for (int sum=0; sum<27; ++sum) {
            const auto w = table[n][t][sum];
            if (!w.profiles) continue;
            int z = sum;
            for (int m=0; m<=3 && n+m<=nmax && t+pairs(m)<=5; ++m) {
                auto& dest = next[n+m][t+pairs(m)][z];
                dest.profiles += w.profiles;
                dest.subsets += w.subsets * choose3[m];
                z = plus[z][point];
            }
        }
        table = next;
    }
    Totals answer{};
    for (int n=nmin; n<=nmax; ++n) for (int t=0; t<=pairs(n)/39; ++t)
        for (int delta=0; delta<=2; ++delta) if (n>=delta && t>=pairs(delta))
            for (int sum=1; sum<27; ++sum) {
                auto w = table[n-delta][t-pairs(delta)][sum];
                answer[n][t][delta].profiles += w.profiles;
                answer[n][t][delta].subsets += w.subsets * (delta == 1 ? 2 : 1);
            }
    return answer;
}

// Recompute the multiplicities and prefix sums without using the search table.
bool valid_order(Mask support, Mask doubles, Mask triples, const std::vector<int>& path) {
    std::array<int,27> occurrences{};
    std::array<bool,27> visited{};
    visited[0] = true; // Every input in this check has nonzero total.
    int u = 0;
    for (int c : path) {
        if (c < 1 || c > 26) return false;
        ++occurrences[c];
        int next = 0;
        for (int power : {1,3,9})
            next += power * (((u/power)%3 + (c/power)%3) % 3);
        if (visited[next]) return false;
        visited[next] = true;
        u = next;
    }
    for (int c=1; c<27; ++c) {
        const int expected = bool(support & bit(c)) + bool(doubles & bit(c))
                             + 2*bool(triples & bit(c));
        if (occurrences[c] != expected) return false;
    }
    return u != 0;
}

enum class Outcome { found, exhausted, limit };

// Grow the path from zero, reserving its final sum. For hard cases, also
// grow backwards from the final sum, choosing the end with fewer options.
class Paths {
public:
    std::vector<int> order;
    Paths(Mask support, Mask doubles, Mask triples) {
        for (Mask m=support; m; m &= m-1) {
            const int c = first(m);
            const int copies = 1 + bool(doubles & bit(c)) + 2*bool(triples & bit(c));
            priority.push_back(c);
            remaining[c] = copies;
            for (int i=0; i<copies; ++i) end = plus[end][c];
            order.resize(order.size()+copies);
        }
        if (!end || order.size()>26) throw std::logic_error("invalid open-path search");
    }

    bool find() {
        // This short pass solves most profiles without generating a random seed.
        if (run(180,false)) return true;
        if (status == Outcome::exhausted) return false;
        std::uint32_t seed=37;
        for (int c : priority) seed=seed*16777619u+unsigned(5*c+remaining[c]);
        std::mt19937 rng(seed);
        for (int trial=0; trial<40; ++trial) {
            // An explicit Fisher-Yates traversal makes the order reproducible.
            for (std::size_t n=priority.size(); n>1; --n)
                std::swap(priority[n-1],priority[rng()%n]);
            const bool two_ends = trial>=6;
            const std::uint64_t budget = trial<6 ? 180 : (trial<26 ? 1600 : 16000);
            if (run(budget,two_ends)) return true;
            if (status == Outcome::exhausted) return false;
        }
        // Unlimited traversal: no search budget can be reported as a disproof.
        return run(0,true);
    }
private:
    std::array<int,27> remaining{};
    std::vector<int> priority;
    int end=0;
    Outcome status=Outcome::limit;
    std::uint64_t nodes_left=0;
    bool unlimited=false, two_ended=false;

    bool run(std::uint64_t budget, bool both) {
        unlimited = budget==0;
        nodes_left = budget;
        two_ended = both;
        status = search(0,int(order.size())-1,0,end,bit(0)|bit(end));
        return status==Outcome::found;
    }

    Outcome search(int lo,int hi,int a,int b,Mask visited) {
        if (!unlimited) {
            if (!nodes_left) return Outcome::limit;
            --nodes_left;
        }
        if (lo==hi) {
            const int c=plus[b][minus[a]];
            if (!remaining[c]) return Outcome::exhausted;
            order[lo]=c;
            return Outcome::found;
        }
        bool backward=false;
        if (two_ended) {
            int left=0, right=0;
            for (int c : priority) if (remaining[c]) {
                left += !(visited & bit(plus[a][c]));
                right += !(visited & bit(plus[b][minus[c]]));
            }
            if (!left || !right) return Outcome::exhausted;
            backward=right<left;
        }
        for (int c : priority) {
            if (!remaining[c]) continue;
            const int q = backward ? plus[b][minus[c]] : plus[a][c];
            if (visited & bit(q)) continue;
            order[backward ? hi : lo]=c;
            --remaining[c];
            const auto result = backward
                ? search(lo,hi-1,a,q,visited|bit(q))
                : search(lo+1,hi,q,b,visited|bit(q));
            ++remaining[c];
            if (result != Outcome::exhausted) return result;
        }
        return Outcome::exhausted;
    }
};

int rank_of(Mask support) {
    Mask span = bit(0);
    int rank=0;
    for (Mask m=support; m; m &= m-1) {
        const int c=first(m);
        if (span & bit(c)) continue;
        for (Mask old=span; old; old &= old-1) {
            const int a=first(old);
            span |= bit(plus[a][c]) | bit(plus[a][minus[c]]);
        }
        ++rank;
    }
    return rank;
}

using Stabilizer = std::vector<const LinearMap*>;
struct Counters {
    Totals actual{};
    std::uint64_t support_orbits=0, profile_orbits=0, path_witnesses=0, lower_rank=0;
    std::array<std::uint64_t,27> powers_of_three{};
    Counters() {
        powers_of_three[0]=1;
        for (int i=1; i<=26; ++i) powers_of_three[i]=3*powers_of_three[i-1];
    }
};

class FiberProfiles {
public:
    FiberProfiles(Mask S,const Stabilizer& stabilizer,Counters& totals,int lo,int hi)
        : support(S), support_sum(total(S)), support_size(size(S)), quotient_rank(rank_of(S)),
          group_of_support(stabilizer), counters(totals), nmin(lo), nmax(hi),
          max_cost(pairs(hi)/39) {}

    void enumerate() {
        // Two triple fibers already cost six pairs, beyond the cutoff five.
        enumerate_doubles(0,0,support,support_sum,0,group_of_support);
        if (max_cost<3) return;
        for (Mask m=support; m; m &= m-1) {
            const int point=first(m);
            const Mask triple=bit(point);
            Stabilizer stabilizer;
            bool minimal=true;
            for (const auto* g : group_of_support) {
                const Mask image=(*g)(triple);
                if (image<triple) { minimal=false; break; }
                if (image==triple) stabilizer.push_back(g);
            }
            if (minimal)
                enumerate_doubles(triple,0,support^triple,plus[support_sum][minus[point]],0,stabilizer);
        }
    }
private:
    const Mask support;
    const int support_sum,support_size,quotient_rank;
    const Stabilizer& group_of_support;
    Counters& counters;
    const int nmin,nmax,max_cost;

    void enumerate_doubles(Mask triples,Mask doubles,Mask available,int sum,int ndoubles,
                           const Stabilizer& stabilizer) {
        const int ntriple=triples!=0;
        const int n=support_size+2*ntriple+ndoubles;
        const int cost=3*ntriple+ndoubles;
        if (n>nmax || cost>max_cost) return;
        unsigned feasible=0;
        for (int delta=0; delta<=2; ++delta) {
            const int k=n+delta;
            if (nmin<=k && k<=nmax && cost+pairs(delta)<=pairs(k)/39)
                feasible |= 1u<<delta;
        }
        if (sum && feasible)
            check_representative(triples,doubles,n,cost,feasible,stabilizer);
        if (n==nmax || cost==max_cost) return;
        while (available) {
            const int c=first(available);
            available &= available-1;
            enumerate_doubles(triples,doubles|bit(c),available,plus[sum][c],ndoubles+1,stabilizer);
        }
    }

    void check_representative(Mask triples,Mask doubles,int n,int cost,unsigned feasible,
                              const Stabilizer& stabilizer) {
        unsigned fixes=0;
        for (const auto* g : stabilizer) {
            const Mask image=(*g)(doubles);
            if (image<doubles) return;
            fixes += image==doubles;
        }
        constexpr unsigned group_order=26*24*18;
        if (!fixes || group_order%fixes) throw std::logic_error("invalid profile stabilizer");
        const auto orbit=group_order/fixes;
        const int free_fibers=support_size-int(triples!=0);
        for (int delta=0; delta<=2; ++delta) if (feasible & (1u<<delta)) {
            auto& w=counters.actual[n+delta][cost+pairs(delta)][delta];
            w.profiles+=orbit;
            w.subsets+=Count(orbit)*counters.powers_of_three[free_fibers]*(delta==1 ? 2 : 1);
            ++counters.profile_orbits;
        }
        // The inverse image of a quotient plane has rank at most three.
        // The separate F3^3 check applies to every such original set, even
        // when repetitions make a projected multiset itself unsequenceable.
        if (quotient_rank<3) { ++counters.lower_rank; return; }
        Paths path(support,doubles,triples);
        if (!path.find()) {
            std::cerr << "Projected permutation tree exhausted: S=" << support
                      << " D=" << doubles << " H=" << triples << '\n';
            throw std::runtime_error("strong projected word required");
        }
        if (!valid_order(support,doubles,triples,path.order))
            throw std::logic_error("projected sequence failed independent verification");
        ++counters.path_witnesses;
    }
};

void check_range(int nmin,int nmax) {
    const auto expected=independent_counts(nmin,nmax);
    const auto group=linear_group();
    Counters counts;
    std::vector<std::uint64_t> seen((1u<<26)/64);
    for (Mask index=0; index<(1u<<26); ++index) {
        const auto flag=std::uint64_t{1}<<(index%64);
        if (seen[index/64]&flag) continue;
        const Mask S=index<<1;
        const int s=size(S);
        if (s>nmax || s+pairs(nmax)/39+2<nmin) continue;
        Stabilizer stabilizer;
        unsigned orbit=0;
        for (const auto& g : group) {
            const Mask image=g(S);
            if (image==S) stabilizer.push_back(&g);
            const Mask address=image>>1;
            auto& word=seen[address/64];
            const auto mark=std::uint64_t{1}<<(address%64);
            if (!(word&mark)) { ++orbit; word|=mark; }
        }
        if (orbit*stabilizer.size()!=group.size()) throw std::logic_error("invalid support orbit");
        ++counts.support_orbits;
        FiberProfiles(S,stabilizer,counts,nmin,nmax).enumerate();
    }
    for (int n=nmin; n<=nmax; ++n) for (int t=0; t<=pairs(n)/39; ++t)
        for (int delta=0; delta<=2; ++delta) {
            const auto actual=counts.actual[n][t][delta], want=expected[n][t][delta];
            if (actual.profiles!=want.profiles || actual.subsets!=want.subsets)
                throw std::logic_error("profile or subset count mismatch at n="+std::to_string(n)+
                                       " t="+std::to_string(t)+" delta="+std::to_string(delta));
            std::cout << "n=" << n << " t=" << t << " delta=" << delta
                      << " profiles=" << decimal(actual.profiles)
                      << " subsets=" << decimal(actual.subsets) << '\n';
        }
    std::cout << "PASS n=" << nmin << ".." << nmax << " support_orbits=" << counts.support_orbits
              << " profile_orbits_with_delta=" << counts.profile_orbits
              << " distinct_full_rank_orders=" << counts.path_witnesses
              << " distinct_lower_rank_profiles=" << counts.lower_rank << '\n';
}
} // namespace ternary

int main(int argc,char** argv) {
    using namespace ternary;
    try {
        init_field();
        if (argc!=3) throw std::invalid_argument("usage: ternary_orders MIN MAX");
        const int lo=std::stoi(argv[1]), hi=std::stoi(argv[2]);
        if (lo<10 || lo>hi || hi>22) throw std::invalid_argument("range must lie within 10..22");
        check_range(lo,hi);
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n'; return 1;
    }
}
