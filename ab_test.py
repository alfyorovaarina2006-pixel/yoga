"""z-тест для двух долей. Запуск: python ab_test.py"""
from math import sqrt
from statistics import NormalDist

N = NormalDist()

def ab(xa, na, xb, nb):
    pa, pb = xa / na, xb / nb
    p = (xa + xb) / (na + nb)
    z = (pb - pa) / sqrt(p * (1 - p) * (1 / na + 1 / nb))
    pval = 2 * (1 - N.cdf(abs(z)))
    h = 1.959964 * sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)
    return pa, pb, z, pval, (pb - pa - h) * 100, (pb - pa + h) * 100

if __name__ == "__main__":
    for name, d in [("Все дни 26.11-10.12", (14, 47, 20, 59))
                    ]:
        pa, pb, z, p, lo, hi = ab(*d)
        print(f"{name}: A={pa:.2%} B={pb:.2%} diff={(pb-pa)*100:+.2f} п.п. "
              f"({pb/pa-1:+.1%}) z={z:.2f} p={p:.3f} CI=[{lo:.1f}; {hi:.1f}]")

def sample_size(p1, p2):
    za, zb = N.inv_cdf(0.975), N.inv_cdf(0.8)
    return (za + zb) ** 2 * (p1*(1-p1) + p2*(1-p2)) / (p2 - p1) ** 2

print("n на вариант:", round(sample_size(0.08, 0.1304)))
