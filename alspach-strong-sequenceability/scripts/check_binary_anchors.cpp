#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using Mask = std::uint32_t;
using Counts = std::array<int,32>;
using Edges = std::vector<Mask>;

int size(Mask set) { return __builtin_popcount(set); }
int first(Mask set) { return __builtin_ctz(set); }
Mask bit(int x) { return Mask{1} << x; }

Mask translate(Mask set, int v) {
    constexpr Mask low[]{0x55555555u,0x33333333u,0x0f0f0f0fu,0x00ff00ffu,0x0000ffffu};
    for (int j=0; j<5; ++j) {
        int step = 1<<j;
        if (v & step) set = ((set & low[j]) << step) | ((set & ~low[j]) >> step);
    }
    return set;
}

struct Matching {
    Counts left;
    std::array<Mask,32> allowed{};
    Edges edges;

    Matching(const Counts& requests, Mask holes) : left(requests) {
        for (int v=1; v<32; ++v) if (left[v]) {
            for (int x=0; x<32; ++x) {
                int y = x^v;
                if (x<y && ((bit(x)|bit(y)) & ~holes)) allowed[v] |= bit(x);
            }
        }
    }

    bool find(Mask free) {
        int best=0, best_slack=32;
        Mask choices=0;
        for (int v=1; v<32; ++v) if (left[v]) {
            Mask candidates = allowed[v] & free & translate(free,v);
            int slack = size(candidates)-left[v];
            if (slack<0) return false;
            if (slack<best_slack) { best=v; best_slack=slack; choices=candidates; }
        }
        if (!best) return true;
        --left[best];
        while (choices) {
            int x = first(choices);
            choices &= choices-1;
            Mask edge = bit(x)|bit(x^best);
            edges.push_back(edge);
            if (find(free^edge)) return true;
            edges.pop_back();
        }
        ++left[best];
        return false;
    }
};

struct Certificate {
    Edges exposed;
    Mask vertices=0;
    std::array<Mask,32> partner{};
};

// Every listed affine three-space is paired with a forbidden number of holes.
std::vector<std::pair<Mask,int>> hole_bounds(const Counts& counts) {
    std::vector<std::pair<Mask,int>> bounds;
    for (int a=1; a<32; ++a) for (int b=a+1; b<32; ++b) for (int c=b+1; c<32; ++c) {
        if (c==(a^b)) continue;
        Mask line=bit(0)|bit(a), plane=line|translate(line,b), h=plane|translate(plane,c);
        if (first(h&~bit(0))!=a || first(h&~line)!=b || first(h&~plane)!=c) continue;
        int internal=0;
        for (int v=1; v<32; ++v) if (h&bit(v)) internal+=counts[v];
        int threshold = internal>=9 ? 5 : internal>=7 ? 6 : internal>=3 ? 7 : 8;
        Mask remaining=~Mask{0};
        while (remaining) {
            Mask coset=translate(h,first(remaining));
            bounds.emplace_back(coset,threshold);
            remaining &= ~coset;
        }
    }
    if (bounds.size()!=620) throw std::logic_error("wrong number of affine three-spaces");
    return bounds;
}

struct Coverage {
    Counts counts;
    int budget;
    bool doubled;
    std::vector<std::pair<Mask,int>> bounds;
    std::vector<Certificate> known;
    std::uint64_t nodes=0, constructions=0;

    Coverage(Counts colors,int k,bool star) : counts(colors),budget(k),doubled(star) {
        if (budget==8) bounds=hole_bounds(counts);
    }

    void record(const Edges& edges, Mask holes) {
        Counts actual{}, degrees{};
        Certificate cert;
        for (Mask edge:edges) {
            if (size(edge)!=2 || !(edge & ~holes)) throw std::logic_error("invalid edge");
            int x=first(edge), y=first(edge^bit(x));
            ++actual[x^y]; ++degrees[x]; ++degrees[y];
            if (!doubled || x!=0) {
                cert.exposed.push_back(edge);
                cert.vertices |= edge;
                cert.partner[x]=bit(y); cert.partner[y]=bit(x);
            }
        }
        if (actual!=counts || (doubled && (degrees[0]!=2 || (holes&1))))
            throw std::logic_error("incorrect differences or doubled vertex");
        for (int x=doubled ? 1 : 0; x<32; ++x)
            if (degrees[x]>1) throw std::logic_error("reused endpoint");
        known.push_back(std::move(cert));
    }

    bool add(Mask holes,bool initial=false) {
        if (!doubled) {
            Matching m(counts,holes);
            if (!m.find(~Mask{0})) return false;
            record(m.edges,holes);
            for (int d=1; d<32; ++d) {
                Edges shifted;
                for (Mask edge:m.edges) shifted.push_back(translate(edge,d));
                record(shifted,translate(holes,d));
            }
            ++constructions;
            return true;
        }
        // The two edges through the known double anchor can use different lifts of 0.
        bool found=false;
        for (int hits=2; hits>=0; --hits)
            for (int v=1; v<32; ++v) if (counts[v])
                for (int u=v+1; u<32; ++u) if (counts[u] && size(holes&(bit(v)|bit(u)))==hits) {
                    Counts rest=counts;
                    --rest[v]; --rest[u];
                    Matching m(rest,holes);
                    if (!m.find(~(bit(0)|bit(v)|bit(u)))) continue;
                    m.edges.push_back(bit(0)|bit(v));
                    m.edges.push_back(bit(0)|bit(u));
                    record(m.edges,holes);
                    found=true;
                    ++constructions;
                    if (!initial || known.size()>=24) return true;
                }
        return found;
    }

    bool prove(Mask holes) {
        ++nodes;
        int slots=budget-size(holes);
        if (slots==1) {
            Mask candidates=~holes;
            if (doubled) candidates &= ~bit(0);
            bool has_certificate=false;
            for (const auto& cert:known) {
                Mask neighbors=0;
                for (Mask scan=holes; scan; scan&=scan-1) neighbors |= cert.partner[first(scan)];
                if (neighbors&holes) continue;
                has_certificate=true;
                candidates &= neighbors;
                if (!candidates) return true;
            }
            if (has_certificate) {
                while (candidates) {
                    Mask x=bit(first(candidates));
                    candidates ^= x;
                    if (!prove(holes|x)) return false;
                }
                return true;
            }
        }
        std::size_t best=known.size();
        int min_hits=33;
        for (std::size_t i=0; i<known.size(); ++i) {
            const auto& cert=known[i];
            int hits=size(cert.vertices&holes);
            if (hits>=min_hits) continue;
            if (slots<=1 && hits==0) return true;
            bool broken=false;
            for (Mask e:cert.exposed) if (!(e&~holes)) { broken=true; break; }
            if (broken) continue;
            if (!slots) return true;
            best=i; min_hits=hits;
            if (!hits) break;
        }
        if (best==known.size()) {
            if (!add(holes)) {
                for (auto [flat,threshold]:bounds)
                    if (size(flat&holes)>=threshold) return true;
                std::cerr << "uncovered holes=" << holes << '\n';
                return false;
            }
            if (!slots) return true;
        }
        // Recursion may extend known, so retain a value copy of the chosen edges.
        Edges branch=known[best].exposed;
        for (Mask edge:branch)
            if (size(edge&~holes)<=slots && !prove(holes|edge)) return false;
        return true;
    }
};

int main(int argc,char** argv) {
    if (argc!=2) return 1;
    std::string mode=argv[1];
    int n=0, k=7;
    bool doubled=false;
    if (mode=="ordinary13") n=13;
    else if (mode=="ordinary14") n=14;
    else if (mode=="double7" || mode=="double8") {
        n=15; doubled=true; k=(mode=="double8" ? 8 : 7);
    } else return 1;

    std::string line;
    std::uint64_t profiles=0, nodes=0, matchings=0;
    while (std::getline(std::cin,line)) {
        std::istringstream input(line);
        Counts counts{};
        int v, length=0;
        while (input>>v) {
            if (v<1 || v>=32 || ++counts[v]>2) return 1;
            ++length;
        }
        if (length!=n) return 1;
        Coverage c(counts,k,doubled);
        if (!c.add(0,true) || !c.prove(doubled ? 0 : bit(0))) {
            std::cerr << "uncovered requests " << line << '\n';
            return 1;
        }
        ++profiles; nodes+=c.nodes; matchings+=c.constructions;
    }
    std::cout << profiles << " profiles, " << nodes << " hole sets, " << matchings << " matching constructions\n";
    return 0;
}
