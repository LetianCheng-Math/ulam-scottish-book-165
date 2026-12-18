"""Exact checks of the finite geometry in the note. Python >= 3.10.

The proof uses continuous choices of minimisers. This script checks examples
and constants only, without approximating those minimisers.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt


def sqdist(x, y):
    assert len(x) == len(y)
    return sum((a - b)**2 for a, b in zip(x, y))


def stereo(x):
    s = sum(a*a for a in x)
    return tuple(2*a/(1+s) for a in x) + ((1-s)/(1+s),)


def axis(d, t):
    return (F(t),) + (F(0),)*(d-1)


def initial():
    R = F(1, 2)
    r = R/128
    for d in (1, 2, 3, 8):
        for chart in (lambda x: x, stereo):
            src = [chart(axis(d,t)) for t in (0, r, R, -R)]
            tgt = [chart(axis(d,t)) for t in (0, R-r, R, -R)]
            rat = [sqdist(tgt[i],tgt[j])/sqdist(src[i],src[j])
                   for i,j in combinations(range(3),2)]
            assert max(rat) >= F(127,2)**2
            assert 1/min(rat) >= F(127,2)**2
            if chart != stereo:
                assert max(rat) == 127**2 and min(rat) == F(1,127**2)
            for i in range(3):
                assert F(1,16) <= sqdist(tgt[i],tgt[3])/sqdist(src[i],src[3]) <= 16


def mesh_bound():
    for d in range(1, 41):
        for B in (2, 16, 128, 256, 512, 4096, 2**40):
            # ceil(16 B sqrt(d)), with no floating point arithmetic.
            M = isqrt(256*B*B*d-1)+1
            J = 16*B*B
            spare = F(1,2*B)-F(2*B,J)
            assert spare > 0 and F(d,M*M) < spare**2


def grid(d, m):
    for idx in product(range(m+1),repeat=d):
        if 0 in idx or m in idx:
            yield tuple(F(2*i,m)-1 for i in idx)


def geometry(d, m):
    delta = F(1,8192)
    anchor = axis(d,2)
    zero = axis(d,0)
    fixed = list(grid(d,m))
    assert len(fixed) == (m+1)**d-(m-1)**d
    assert len(fixed) <= 2*d*(m+1)**(d-1)
    fixed.append(axis(d,3))
    for z in fixed:
        before = sqdist(z,anchor)
        after = sqdist(z,zero)
        assert before <= 9*after and after <= 9*before
        def normal(u):
            v = stereo(tuple(delta*a for a in u))
            assert sum(a*a for a in v)==1
            return v
        source_sq, target_sq = (sqdist(normal(z),normal(x)) for x in (anchor,zero))
        assert delta**2*before <= source_sq <= 4*delta**2*before
        assert delta**2*after <= target_sq <= 4*delta**2*after
        assert F(1,36) <= target_sq/source_sq <= 36
        # Distance to the segment [2e,3e] is attained at the nearer endpoint.
        if z != fixed[-1]:
            assert z[0] <= 1 and before >= 1
    return len(fixed)-1


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    initial()
    mesh_bound()
    print("Initial ratios and 280 mesh bounds verified.")
    for d,m in ((1,32),(2,256),(3,16),(4,6)):
        count=geometry(d,m)
        print(f"d={d}, subdivisions={m}, boundary vertices={count} verified.")
