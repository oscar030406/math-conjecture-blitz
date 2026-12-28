// The finite lemmas on rows with 32 points in the section that proves the
// binary theorem.
//   part 1: the lemma with the table of nine types (segment sets with at most
//           seven elements)
//   part 2: parts (a), (b), (c) of the lemma on segment sets with at least nine
//           elements, where functionals reserve half of a row
//   part 3: part (d) of that lemma (two adjacent whole segment sets)
// Vectors are the numbers 0..31 with exclusive or, sets are 32-bit masks.
// The sets come from certificates/binary_five.json, which lists one set from
// each orbit of GL(5,2).  A route of B is an ordering of B with sum 0 whose
// partial sums p_2, p_4, ... (left) and p_1, p_3, ... (right) are nonzero and
// pairwise distinct on each side.  Every route that the search finds is
// checked again by check_route.
//
//   g++ -std=c++20 -O3 -march=native -pthread check_binary_sections.cpp
//   ./a.out certificates/binary_five.json
#include <algorithm>
#include <array>
#include <atomic>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <deque>
#include <fstream>
#include <iterator>
#include <map>
#include <mutex>
#include <set>
#include <string>
#include <thread>
#include <vector>
using namespace std;
using Mask = uint32_t;
using Order = vector<int>;

[[noreturn]] void fail(const char* what) { printf("FAIL: %s\n", what); exit(1); }
bool odd(Mask x) { return popcount(x) & 1; }
bool has(Mask s, int x) { return s >> x & 1; }
int total(Mask s) { int r = 0; for (; s; s &= s - 1) r ^= countr_zero(s); return r; }
Mask translate(Mask s, int d) { Mask r = 0; for (; s; s &= s - 1) r |= 1u << (countr_zero(s) ^ d); return r; }
Mask level(int f, int v) { Mask r = 0; for (int x = 0; x < 32; x++) if (odd(x & f) == v) r |= 1u << x; return r; }
Mask span(Mask s) { Mask r = 1; for (; s; s &= s - 1) r |= translate(r, countr_zero(s)); return r; }
Mask mask_of(const vector<int>& v) { Mask r = 0; for (int x : v) r |= 1u << x; return r; }
template <class F> void parallel(int n, F f) {
  atomic<int> next{0};
  vector<thread> pool;
  for (unsigned t = max(1u, thread::hardware_concurrency()); t--;)
    pool.emplace_back([&] { for (int i; (i = next++) < n;) f(i); });
  for (auto& t : pool) t.join();
}

// The representatives with sum 0; an even set gets the element 0.
vector<Mask> read_classes(const char* path) {
  ifstream in(path);
  string s((istreambuf_iterator<char>(in)), {});
  vector<Mask> result;
  int depth = 0, part = 0, item = 0;   // [layer [rows [[set],[order],[order]] ...] [extensions]]
  for (size_t i = 0; i < s.size(); i++) {
    if (s[i] == ']') { depth--; continue; }
    if (s[i] != '[') continue;
    depth++;
    if (depth == 2) part = 0;
    if (depth == 3) part++;
    if (depth == 4) item = 0;
    if (depth == 5 && part == 1 && ++item < 4 && item != 2) {   // the set and its complement
      Mask m = 0;
      for (size_t j = i + 1; s[j] != ']'; j++)
        if (isdigit(s[j])) { int v = atoi(&s[j]); m |= 1u << v; while (isdigit(s[j + 1])) j++; }
      if (total(m) == 0) result.push_back(popcount(m) % 2 ? m : m | 1);
    }
  }
  if (result.size() != 176) fail("expected 176 classes of sets with sum 0");
  return result;
}

// ---------------------------------------------------------------- part 1
struct Relation {
  vector<int> set;
  vector<Mask> side;            // the sets that occur on one side
  vector<vector<int>> partners; // partners[i]: the opposite sides that occur with side[i]
};
Relation all_routes(Mask b) {
  Relation r;
  for (int x = 0; x < 32; x++) if (has(b, x)) r.set.push_back(x);
  set<array<Mask, 2>> pairs;
  Order a = r.set;
  do {
    Mask seen[2] = {0, 0};
    int p = 0;
    bool good = true;
    for (size_t i = 0; i + 1 < a.size() && good; i++) {
      p ^= a[i];
      Mask& s = seen[i % 2 == 0];
      good = p != 0 && !has(s, p);
      s |= 1u << p;
    }
    if (good) pairs.insert({seen[0], seen[1]});
  } while (next_permutation(a.begin(), a.end()));
  map<Mask, int> id;
  for (auto& p : pairs) if (id.try_emplace(p[0], r.side.size()).second) r.side.push_back(p[0]);
  r.partners.resize(r.side.size());
  for (auto& p : pairs) r.partners[id.at(p[0])].push_back(id.at(p[1]));
  return r;
}

using Map = array<uint8_t, 32>;   // a linear map as a table of values
vector<Map> positions(Mask b) {   // one map for each image of b under GL(5,2)
  auto image = [&](const Map& m) { Mask r = 0; for (Mask t = b; t; t &= t - 1) r |= 1u << m[countr_zero(t)]; return r; };
  Map id;
  for (int i = 0; i < 32; i++) id[i] = i;
  map<Mask, Map> seen{{image(id), id}};
  deque<Map> queue{id};
  while (!queue.empty()) {
    Map m = queue.front();
    queue.pop_front();
    for (int g = 0; g < 2; g++) {
      Map z = m;
      for (auto& x : z) x = g ? ((x << 1) & 31) | (x >> 4) : (x & 1 ? x ^ 2 : x);
      if (seen.try_emplace(image(z), z).second) queue.push_back(z);
    }
  }
  vector<Map> r;
  for (auto& p : seen) r.push_back(p.second);
  return r;
}
vector<int> side_orbits(const Relation& c) {   // sides up to linear maps that preserve c.set
  vector<int> basis;
  Mask sp = 1, all = mask_of(c.set);
  for (int x : c.set) if (!has(sp, x)) { basis.push_back(x); sp |= translate(sp, x); }
  vector<Map> maps;
  Map m{};
  auto go = [&](auto&& self, size_t k, vector<int> done) -> void {
    if (k == basis.size()) {
      Mask im = 0;
      for (int x : c.set) im |= 1u << m[x];
      if (im == all) maps.push_back(m);
      return;
    }
    for (int y : c.set) {
      bool fresh = true;
      for (int x : done) fresh &= m[x] != y;
      if (!fresh) continue;
      auto more = done;
      for (int x : done) { m[x ^ basis[k]] = m[x] ^ y; more.push_back(x ^ basis[k]); }
      self(self, k + 1, more);
    }
  };
  go(go, 0, {0});
  vector<int> r;
  set<Mask> seen;
  for (size_t i = 0; i < c.side.size(); i++) {
    if (seen.count(c.side[i])) continue;
    r.push_back(i);
    for (auto& g : maps) { Mask im = 0; for (Mask t = c.side[i]; t; t &= t - 1) im |= 1u << g[countr_zero(t)]; seen.insert(im); }
  }
  return r;
}

void small_segments(const vector<Mask>& classes) {
  vector<Relation> type;
  for (Mask b : classes) if (popcount(b) <= 7) type.push_back(all_routes(b));
  if (type.size() != 9) fail("expected nine types");
  // One entry for each choice of C, U, b, d: the forbidden sets {b} + (R + d), padded to four points.
  vector<vector<array<uint8_t, 4>>> limits;
  for (auto& c : type) for (int u : side_orbits(c)) for (int b = 1; b < 32; b++) for (int d : {0, b}) {
    vector<array<uint8_t, 4>> f;
    for (int r : c.partners[u]) {
      Mask s = c.side[r];
      if (has(s, b)) continue;
      array<uint8_t, 4> z;
      z.fill(b);
      for (int k = 1; s; s &= s - 1) z[k++] = countr_zero(s) ^ d;
      f.push_back(z);
    }
    limits.push_back(f);
  }
  printf("segments with at most seven terms: %zu types, %zu restrictions\n", type.size(), limits.size());
  puts("  set                     images  |S|  min|X|  min|N(X)|");
  using Bits = array<uint64_t, 9>;
  auto count = [](const Bits& b) { int c = 0; for (auto x : b) c += popcount(x); return c; };
  for (auto& b : type) {
    int n = b.side.size();
    vector<Bits> next(n, Bits{});
    for (int i = 0; i < n; i++) for (int j : b.partners[i]) next[i][j >> 6] |= 1ull << (j & 63);
    vector<int> index(1 << 20, -1);
    vector<array<Bits, 2>> table;   // for each forbidden set: the sides that avoid it, and their partners
    for (int k = 0; k < 1 << 20; k++) {
      array<int, 4> z = {k >> 15, k >> 10 & 31, k >> 5 & 31, k & 31};
      sort(z.begin(), z.end());
      int key = z[0] << 15 | z[1] << 10 | z[2] << 5 | z[3];
      if (index[key] < 0) {
        Mask f = 1u << z[0] | 1u << z[1] | 1u << z[2] | 1u << z[3];
        array<Bits, 2> t{};
        for (int i = 0; i < n; i++) if (!(b.side[i] & f)) {
          t[0][i >> 6] |= 1ull << (i & 63);
          for (int w = 0; w < 9; w++) t[1][w] |= next[i][w];
        }
        index[key] = table.size();
        table.push_back(t);
      }
      index[k] = index[key];
    }
    auto pos = positions(mask_of(b.set));
    int least[2] = {n + 1, n + 1};
    mutex lock;
    parallel(pos.size(), [&](int i) {
      Map inverse;
      for (int x = 0; x < 32; x++) inverse[pos[i][x]] = x;
      int low[2] = {n + 1, n + 1};
      for (auto& l : limits) {
        array<Bits, 2> t{};
        for (auto& f : l) {
          auto& s = table[index[inverse[f[0]] << 15 | inverse[f[1]] << 10 | inverse[f[2]] << 5 | inverse[f[3]]]];
          for (int w = 0; w < 9; w++) { t[0][w] |= s[0][w]; t[1][w] |= s[1][w]; }
        }
        for (int k = 0; k < 2; k++) low[k] = min(low[k], count(t[k]));
      }
      lock_guard<mutex> guard(lock);
      for (int k = 0; k < 2; k++) least[k] = min(least[k], low[k]);
    });
    string name;
    for (int x : b.set) name += (name.empty() ? "" : ",") + to_string(x);
    printf("  %-22s %7zu %4d %7d %7d\n", name.c_str(), pos.size(), n, least[0], least[1]);
    if (least[0] < 1) fail("no partner for a small segment");
    if (b.set.size() != 3 && least[0] + least[1] <= n) fail("small segments cannot be joined");
  }
}

// ---------------------------------------------------------------- parts 2 and 3
Mask check_route(const Order& a, Mask b, Mask left, Mask right) {   // returns the right side, or 0
  Mask used = 0, seen[2] = {0, 0};
  int p = 0;
  for (size_t i = 0; i < a.size(); i++) {
    if (!has(b, a[i]) || has(used, a[i])) return 0;
    used |= 1u << a[i];
    p ^= a[i];
    if (i + 1 == a.size()) break;
    Mask& s = seen[i % 2 == 0];
    if (p == 0 || has(s, p)) return 0;
    s |= 1u << p;
  }
  return used == b && p == 0 && !(seen[0] & ~left) && !(seen[1] & ~right) ? seen[1] : 0;
}
// Search for a route of b with its left side in `left` and its right side in
// `right`, from both ends, with random restarts.
struct Search {
  uint64_t seed;
  long budget = 0;
  Order front{}, back{};
  unsigned random() { seed ^= seed << 13; seed ^= seed >> 7; seed ^= seed << 17; return seed >> 20; }
  // x and y are the ends; `same`: both lie on one side.  own: free points on the side of x.
  bool go(Mask t, int x, int y, bool same, Mask own, Mask other) {
    if (!(t & (t - 1))) {
      if (same || countr_zero(t) != (x ^ y)) return false;
      front.push_back(x ^ y);
      return true;
    }
    if (--budget < 0) return false;
    Mask here = own | 1u << x | (same ? 1u << y : 0), there = other | (same ? 0 : 1u << y);
    for (Mask s = t; s; s &= s - 1) if (!(translate(here, countr_zero(s)) & there)) return false;
    Mask cx = translate(t, x) & other, cy = translate(t, y) & (same ? other : own);
    if (!cx || !cy) return false;
    bool f = popcount(cx) < popcount(cy) || (popcount(cx) == popcount(cy) && (random() & 1));
    int end = f ? x : y;
    vector<pair<int, int>> choice;
    for (Mask c = f ? cx : cy; c; c &= c - 1) {
      int z = countr_zero(c);
      Mask beyond = f || !same ? (f ? own : other) : own;
      int free = popcount(translate(t & ~(1u << (end ^ z)), z) & beyond) + popcount(translate(here, end ^ z) & there);
      choice.push_back({free * 8 + int(random() & 15), z});
    }
    sort(choice.begin(), choice.end());
    for (auto [key, z] : choice) {
      Mask rest = t & ~(1u << (end ^ z));
      Order& o = f ? front : back;
      o.push_back(end ^ z);
      bool found = f ? go(rest, z, y, !same, other & ~(1u << z), own)
                     : same ? go(rest, x, z, false, own, other & ~(1u << z)) : go(rest, x, z, true, own & ~(1u << z), other);
      if (found) return true;
      o.pop_back();
      if (budget < 0) return false;
    }
    return false;
  }
  Mask route(Mask b, Mask left, Mask right, int tries, long nodes) {   // the right side of a checked route, or 0
    for (int k = 0; k < tries; k++) {
      budget = nodes << min(k / 4, 8);
      front.clear();
      back.clear();
      if (go(b, 0, 0, false, left, right)) {
        front.insert(front.end(), back.rbegin(), back.rend());
        Mask r = check_route(front, b, left, right);
        if (!r) fail("the search returned a wrong route");
        return r;
      }
      if (budget >= 0) return 0;
    }
    return 0;
  }
};
Mask plus_side(int f) { return level(f, 0) & ~1u; }
Mask minus_side(int f, int b) { return level(f, 1) & ~(1u << b); }

void large_segments(const vector<Mask>& classes) {
  vector<Mask> large;
  for (Mask b : classes) if (popcount(b) >= 9) large.push_back(b);
  vector<Mask> four;   // every set of at most four nonzero points lies in one of these
  for (int a = 1; a < 32; a++) for (int b = a + 1; b < 32; b++) for (int c = b + 1; c < 32; c++) for (int d = c + 1; d < 32; d++)
    four.push_back(1u << a | 1u << b | 1u << c | 1u << d);
  atomic<int> rows{0}, columns{0}, ends{0}, full{0}, whole{0}, rank4{0};
  auto raise = [](atomic<int>& m, int v) { int o = m; while (o < v && !m.compare_exchange_weak(o, v)) {} };
  parallel(large.size(), [&](int i) {
    Mask b = large[i];
    Search s{i * 31337ull + 11};
    bool is_whole = !has(b, 0) && span(b) == (b | 1);
    if (is_whole) whole++;
    // (a) ok[k][f][g]: left side in plus_side(f), right side in plus_side(g) for k = 0
    // and in minus_side(g, k) for k > 0.  Whole segments: equal signs, left point j.
    auto weak = [&](auto ok) {   // functions with fewer than nine partners, over all a and c
      for (int a = 1; a < 32; a++) for (int c = 1; c < 32; c++) for (int sign = 0; sign < 2; sign++) {
        int row = 0, column = 0;
        for (int f = 1; f < 32; f++) if (odd(f & a)) { int t = 0; for (int g = 1; g < 32; g++) if (odd(g & c)) t += ok(sign, a, c, f, g); row += t < 9; }
        for (int g = 1; g < 32; g++) if (odd(g & c)) { int t = 0; for (int f = 1; f < 32; f++) if (odd(f & a)) t += ok(sign, a, c, f, g); column += t < 9; }
        raise(rows, row);
        raise(columns, column);
      }
    };
    if (!is_whole) {
      vector<array<array<char, 32>, 32>> ok(32);
      for (int k = 0; k < 32; k++) for (int f = 1; f < 32; f++) for (int g = 1; g < 32; g++)
        ok[k][f][g] = f != g && (!k || odd(k & g)) && s.route(b, plus_side(f), k ? minus_side(g, k) : plus_side(g), 10, 1000);
      weak([&](int sign, int, int c, int f, int g) { return ok[sign ? c : 0][f][g]; });
    } else {
      auto trace = [&](int f) { return level(f, 1) & b; };
      auto distinct = [&](int f, int g) { return trace(f) && trace(g) && trace(f) != trace(g); };
      for (int f = 1; f < 32; f++) for (int g = 1; g < 32; g++) if (distinct(f, g)) {
        if (!s.route(b, plus_side(f), plus_side(g), 60, 2000)) fail("whole segment, both signs plus");
        for (int a = 1; a < 32; a++) if (odd(a & f)) for (int c = 1; c < 32; c++) if (odd(c & g))
          if (!s.route(b, minus_side(f, a), minus_side(g, c), 60, 2000)) fail("whole segment, both signs minus");
      }
      weak([&](int, int, int, int f, int g) { return distinct(f, g); });
    }
    // (b) does this left side work with every right side that misses at most four nonzero points?
    auto serves = [&](Mask left, Mask domain, vector<Mask> open) {
      while (!open.empty()) {
        Mask r = s.route(b, left, domain & ~open.back(), 24, 2000);
        if (!r) return false;
        erase_if(open, [&](Mask f) { return !(f & r); });
      }
      return true;
    };
    array<bool, 32> plus{};
    for (int f = 1; f < 32; f++) plus[f] = serves(plus_side(f), ~1u, four);
    for (int a = 1; a < 32; a++) {
      int p = 0, m = 0;
      for (int f = 1; f < 32; f++) if (odd(f & a)) { p += !plus[f]; m += !serves(minus_side(f, a), ~1u, four); }
      raise(ends, max(p, m));
      if (span(b) == ~0u) raise(full, m);
    }
    // (c) rank four: both sides miss at most four nonzero points of the span
    if (span(b) != ~0u) {
      rank4++;
      Mask h = span(b);
      vector<Mask> inside;
      for (Mask f : four) if (!(f & ~h)) inside.push_back(f);
      for (Mask f : inside) if (!serves(h & ~1u & ~f, h & ~1u, inside)) fail("rank four, both sides restricted");
    }
  });
  printf("segments with at least nine terms: %zu classes, %d of them whole, %d of rank four\n", large.size(), whole.load(), rank4.load());
  printf("  (a) left functions with fewer than nine partners: at most %d, right functions: at most %d\n", rows.load(), columns.load());
  printf("  (b) functions that fail for some right side: at most %d; rank five and sign minus: at most %d\n", ends.load(), full.load());
  if (rows > 4 || columns > 2) fail("part (a)");
  if (ends > 2 || full > 0) fail("part (b)");
}

void adjacent_whole_segments() {
  // Subspaces are kernels of e1, e2 (0 gives all of K).  Linear maps preserve the statement, so
  // one choice of (e1, e2, f, g, b) for each set of linear relations and each list of values at b suffices.
  set<pair<int, int>> seen;
  vector<array<int, 5>> cases;
  for (int e1 = 0; e1 < 32; e1++) for (int e2 = 0; e2 < 32; e2++) for (int f = 1; f < 32; f++) for (int g = 1; g < 32; g++) {
    if (f == e1 || g == e2 || (e1 == e2 && (f == g || (f ^ g) == e1))) continue;
    int v[4] = {e1, e2, f, g}, relations = 0;
    for (int m = 0; m < 16; m++) { int x = 0; for (int i = 0; i < 4; i++) if (m >> i & 1) x ^= v[i]; if (!x) relations |= 1 << m; }
    for (int b = 1; b < 32; b++) {
      int values = 0;
      for (int i = 0; i < 4; i++) values |= odd(v[i] & b) << i;
      if (seen.insert({relations, values}).second) cases.push_back({e1, e2, f, g, b});
    }
  }
  parallel(cases.size(), [&](int i) {
    auto [e1, e2, f, g, b] = cases[i];
    Mask b1 = level(e1, 0) & ~1u, b2 = level(e2, 0) & ~1u, all = ~1u & ~(1u << b);
    Search s{i * 7919ull + 3};
    auto works = [&](Mask r) { return s.route(b1, plus_side(f), r, 6, 400) && s.route(b2, plus_side(g), all & ~r, 6, 400); };
    for (int exchange = 0; exchange < 2; exchange++) for (int m = 1; m < 32; m++) if (odd(m & b)) {
      Mask p = plus_side(m), q = all & ~p;
      if (!exchange) { if (works(p) || works(q)) return; continue; }
      for (int u = 1; u < 32; u++) if (has(p, u)) for (int v = 1; v < 32; v++) if (has(q, v)) {
        Mask r = (p & ~(1u << u)) | 1u << v;
        if (works(r) || works(all & ~r)) return;
      }
    }
    fail("two adjacent whole segments");
  });
  printf("two adjacent whole segments: %zu cases\n", cases.size());
}

int main(int argc, char** argv) {
  auto classes = read_classes(argc > 1 ? argv[1] : "certificates/binary_five.json");
  small_segments(classes);
  large_segments(classes);
  adjacent_whole_segments();
  puts("PASS");
}
