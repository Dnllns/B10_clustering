import numpy as np, sympy as sp
def rb(x): return np.where(x==0,0,1+(x-1)%9)
P=np.arange(1000); p,i=P//100,P%100
for off in (9973,9974,9975,12345,7,1,10**4+5,999999):
    N=(p[:,None]*10+p[None,:])*off + i[:,None]*100 + i[None,:]
    R=rb(N)   # k=1: exp_1(n)=n
    print(off, off%9, 'disc_T=',int((R!=R.T).sum()))
# prueba simbólica: n mod 9 simétrico en (p,i)<->(q,j)
p_,q_,i_,j_,o=sp.symbols('p q i j o',integer=True)
n=(10*p_+q_)*o+100*i_+j_
d=sp.expand(n - n.subs({p_:q_,q_:p_,i_:j_,j_:i_},simultaneous=True))
print('n - n_swap =',sp.factor(d),' -> divisible por 9:', all(c%9==0 for c in sp.Poly(d,p_,q_,i_,j_,o).coeffs()))
