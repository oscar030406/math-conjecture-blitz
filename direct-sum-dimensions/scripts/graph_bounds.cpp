// Second computation of the two constants of Section 4 (Theorems 4.3 and 4.4), with its own minimisation method.
// Build: g++ -O2 -o graph_bounds graph_bounds.cpp. No arguments.
// Lower bound: alpha = 0.212, delta = 0.136, eta = 1e-4. For every grid density u = j eta in
// (alpha - eta, 1 - delta), minimise I / log2(1/s) over a in [0, alpha - eta] and d in [0, min(delta, 1 - u)],
// where s = u - a + d and I = H(s) - u H(a/u) - (1 - u) H(d/(1 - u)); report the largest minimum c and
// sigma >= 2 / (alpha + delta + c). Upper bound: the least theta with
// H(u) <= H(theta) + (1 - u/2) H(min(1/2, theta/(1 - u/2))) for all u, found by bisection.
#include <algorithm>
#include <cmath>
#include <cstdio>

static double H(double x) {
    if (x <= 0 || x >= 1) return 0;
    return -(x * std::log2(x) + (1 - x) * std::log2(1 - x));
}

static double cost(double u, double a, double d) {
    double s = u - a + d;
    double info = H(s) - u * H(a / u) - (1 - u) * H(d / (1 - u));
    return std::max(info, 0.0) / std::log2(1 / s);
}

// Minimum over the rectangle: a coarse grid, then a pattern search that halves its step when no
// neighbouring point is better.
static double cheapest(double u, double amax, double dmax) {
    const int n = 30;
    double best = 1e18, ba = 0, bd = 0;
    for (int i = 0; i <= n; i++)
        for (int j = 0; j <= n; j++) {
            double a = amax * i / n, d = dmax * j / n, v = cost(u, a, d);
            if (v < best) { best = v; ba = a; bd = d; }
        }
    double sa = amax / n, sd = dmax / n;
    while (sa > 1e-9 || sd > 1e-9) {
        bool moved = false;
        for (int di = -1; di <= 1; di++)
            for (int dj = -1; dj <= 1; dj++) {
                double a = std::clamp(ba + di * sa, 0.0, amax), d = std::clamp(bd + dj * sd, 0.0, dmax);
                double v = cost(u, a, d);
                if (v < best - 1e-15) { best = v; ba = a; bd = d; moved = true; }
            }
        if (!moved) { sa /= 2; sd /= 2; }
    }
    return best;
}

int main() {
    const double alpha = 0.212, delta = 0.136, eta = 1e-4;
    double worst = 0, where = 0;
    int count = 0;
    for (long j = 1; j * eta < 1 - delta; j++) {
        double u = j * eta;
        if (u <= alpha - eta) continue;
        count++;
        double c = cheapest(u, alpha - eta, std::min(delta, 1 - u));
        if (c > worst) { worst = c; where = u; }
    }
    double total = alpha + delta + worst;
    std::printf("lower: %d grid densities, largest cost %.5f at u = %.4f, total %.5f -> sigma >= %.4f\n",
                count, worst, where, total, 2 / total);

    auto admissible = [](double th) {
        for (int k = 1; k < 40000; k++) {
            double u = k / 40000.0;
            if (H(u) > H(th) + (1 - u / 2) * H(std::min(0.5, th / (1 - u / 2)))) return false;
        }
        return true;
    };
    double lo = 0.05, hi = 0.2;
    for (int it = 0; it < 60; it++) {
        double mid = (lo + hi) / 2;
        if (admissible(mid)) hi = mid; else lo = mid;
    }
    std::printf("upper: least theta = %.7f -> S(k,k) <= %.4f k\n", hi, 1 / hi);
}
