import numpy as np
import scipy.integrate as spi

def f(x):
    return x**2

a, b = 0, 2
n_samples = 200_000

rng = np.random.default_rng(42)
x = rng.uniform(a, b, size=n_samples)

mc_integral = (b - a) * np.mean(f(x))
print("Monte Carlo (mean):", mc_integral)

def monte_carlo_hit_or_miss(f, a, b, n=200_000, seed=42):
    rng = np.random.default_rng(seed)
    x = rng.uniform(a, b, size=n)
    y_max = max(f(a), f(b))
    y = rng.uniform(0, y_max, size=n)
    hits = y <= f(x)
    return (b - a) * y_max * np.mean(hits)
print("Monte Carlo (hit-or-miss):", monte_carlo_hit_or_miss(f, a, b))

result, error = spi.quad(f, 0, 2)
print("quad:", result, "abs error est:", error)