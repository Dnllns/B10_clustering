import numpy as np, time
def val(n,k):
    x=int("".join(str(int(c)**k) for c in str(n)))
    return 0 if x==0 else 1+(x-1)%9
def imagen(k,off):
    P=np.arange(1000)
    p,i=P//100,P%100
    N=(p[:,None]*10+p[None,:])*off + i[:,None]*100 + i[None,:]  # n = (10p+q)*off + 100 i + j
    cache={}
    flat=N.ravel().tolist()
    out=np.empty(len(flat),dtype=np.int64)
    for t,n in enumerate(flat):
        v=cache.get(n)
        if v is None: v=cache[n]=val(n,k)
        out[t]=v
    return out.reshape(1000,1000)
def d4(R):
    n=R.shape[0]; I,J=np.indices(R.shape); r=n-1
    return {'transpuesta':R[J,I],'antitranspuesta':R[r-J,r-I],'reflexion_horizontal':R[r-I,J],
            'reflexion_vertical':R[I,r-J],'rotacion_90':R[J,r-I],'rotacion_180':R[r-I,r-J],'rotacion_270':R[r-J,I]}
for k in (1,2,3,4):
    t0=time.time()
    R=imagen(k,10**4)
    D={nm:int((R!=U).sum()) for nm,U in d4(R).items()}
    # intercambio de bloques (p,q)<->(q,p) sin transponer el interior
    S=R.reshape(10,100,10,100).transpose(0,2,1,3)
    blk=int((S!=S.transpose(1,0,2,3)).sum())
    Re=imagen(k,9973); te=int((Re!=Re.T).sum())
    print(f"k={k} d:{D} bloques={blk} | e(9973): disc_T={te} coinc={1-te/1e6:.6f} ({time.time()-t0:.0f}s)")
print("9973 mod 9 =",9973%9)
