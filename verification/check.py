"""Use physical Kraus matrices to examine all sixteen combinations. Requires NumPy."""
import numpy as np
from itertools import product


def local(t,index,direction,rare,floor):
    v = np.array([direction*index*np.sqrt(t),1.0])
    P = np.outer(v,v)/(v@v)
    a,b = .9+floor*t*t,floor*t*t
    if not rare:
        a,b = 1-a,1-b
    return np.sqrt(a)*P + np.sqrt(b)*(np.eye(2)-P)


def test(t,floor):
    state = np.diag([1.,t])/np.sqrt(1+t*t)
    score = 0
    ratio = []
    for x,y,a,b in product((0,1),repeat=4):
        out = local(t,x,1,a,floor) @ state @ local(t,y,-1,b,floor).T
        prob = np.sum(out**2)
        score += (-1)**(x*y+a+b)*prob
        if prob>1e-19:
            # For a normalized pure state the concurrence is twice the
            # product of the two Schmidt coefficients.
            ratio.append(2*np.prod(np.linalg.svd(out/np.sqrt(prob),compute_uv=False))
                         /(2*t/(1+t*t)))
    return (score-2)/t**2,min(ratio)


for t in [.1,.08,.03,.01,.001,.0001]:
    gain,minimum = test(t,.01)
    assert gain>1 and minimum>1/128
    print(t, round(gain,6),round(minimum,6))

# The unperturbed protocol still violates but a click kills entanglement.
g,r = test(.1,0)
assert g>1 and r<1e-10

# Each possible past parity string has positive probability under padding.
K = 9
for h in product((0,1),repeat=K-1):
    q = (1+1/np.sqrt(2))/2
    weights = [1.0]
    for win in h:
        weights.append(q/.75 if win else (1-q)/.25)
        posterior = 1/(sum(weights)+K-len(weights))
        assert posterior>=1/(8*K)
print("all short public histories checked and rank-one variant rejected")
