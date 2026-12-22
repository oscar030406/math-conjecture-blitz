// Second computation of the constants of Section 4 (Theorems 4.3 and 4.4), written separately from graph_bounds.py.
// Build: g++ -O2 -o graph_bounds graph_bounds.cpp. No arguments.
// Lower bound: alpha = 0.212, delta = 0.136, eta = 1e-4. Every grid density u = j eta in (alpha - eta, 1 - delta)
// gets a = alpha - eta and d = min(delta, (1 - u)(1 - a/u)); with s = u - a + d and
// I = H(s) - u H(a/u) - (1 - u) H(d/(1 - u)), report the largest cost I / log2(1/s), called c, and
// sigma >= 2 / (alpha + delta + c). Upper bound: the least theta with
// H(u) <= H(theta) + (1 - u/2) H(min(1/2, theta/(1 - u/2))) for all u on a grid, found by bisection, and the
// failure of this inequality at theta = 1/8.3826, u = 0.522.
#include <algorithm>
#include <cmath>
#include <cstdio>

static double H(double x) {
    if (x <= 0 || x >= 1) return 0;
    return -(x * std::log2(x) + (1 - x) * std::log2(1 - x));
}

static double gap(double th, double u) {
    return H(u) - H(th) - (1 - u / 2) * H(std::min(0.5, th / (1 - u / 2)));
}

int main() {
    const double alpha = 0.212, delta = 0.136, eta = 1e-4;
    double worst = -1, where = 0, worstInfo = 0, worstS = 0;
    int count = 0;
    for (long j = 1; j * eta < 1 - delta; j++) {
        double u = j * eta;
        if (u <= alpha - eta) continue;
        count++;
        double a = alpha - eta, d = std::min(delta, (1 - u) * (1 - a / u)), s = u - a + d;
        double info = H(s) - u * H(a / u) - (1 - u) * H(d / (1 - u));
        double cost = info / std::log2(1 / s);
        if (cost > worst) { worst = cost; where = u; worstInfo = info; worstS = s; }
    }
    double total = alpha + delta + worst;
    std::printf("lower: %d grid densities, largest cost %.7f at u = %.4f (I = %.6f, s = %.5f), total %.7f -> sigma >= %.4f\n",
                count, worst, where, worstInfo, worstS, total, 2 / total);

    auto holds = [](double th) {
        for (int k = 1; k < 40000; k++)
            if (gap(th, k / 40000.0) > 0) return false;
        return true;
    };
    double lo = 0.05, hi = 0.2;
    for (int it = 0; it < 60; it++) {
        double mid = (lo + hi) / 2;
        if (holds(mid)) hi = mid; else lo = mid;
    }
    std::printf("upper: least theta = %.7f -> S(k,k) <= %.4f k; at theta = 1/8.3826, u = 0.522 the gap is %.2e\n",
                hi, 1 / hi, gap(1 / 8.3826, 0.522));
}
