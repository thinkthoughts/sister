"""Exploratory exact arithmetic for RLT-QFA-NOTE-001; no external dependencies."""
from fractions import Fraction as F

def g(x):
    return 2*x/(1+4*x)

def certificate(n, tau, eta, k):
    return (n >= 1 and eta > 0 and k > 0
            and g(F(121,49)) + F(3,4*n) < tau-eta
            and g(F(25,9)) > tau+eta
            and (k*tau).denominator == 1
            and 2*k*eta**2 >= 2)

n, tau, eta, k = 400, F(457,1000), F(1,1000), 1_000_000
assert certificate(n,tau,eta,k)
assert tau-eta-g(F(121,49))-F(3,4*n) == F(389,4264000)
assert g(F(25,9))-tau-eta == F(39,54500)
assert k*tau == 457_000
assert 2*k*eta**2 == 2
assert not certificate(n,F(460,1000),eta,k)
assert not certificate(100,tau,eta,k)
fib = set()
a,b = 0,1
while a < n:
    fib.add(a)
    a,b = b,a+b
assert sorted(fib) == [0,1,2,3,5,8,13,21,34,55,89,144,233,377]
for m in range(2,65):
    a,b = 0,1
    for step in range(1,m*m+1):
        a,b = b,(a+b)%m
        if (a,b) == (0,1):
            break
    else:
        raise AssertionError(f"no return for modulus {m}")
print("PASS: exact rational margins, count, exponent parameter, exceptions,")
print("      two unsuitable parameter choices refused, modular returns 2–64.")
print("Exploratory checks only; conditional on note assumptions; not VERIFIED_PASS.")
