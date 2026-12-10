import sys
sys.path.insert(0,'.')
from v1h import rep, rbp_lit, expk, rbm_lit
def mat(b,k,n0,w,h,rb=rbp_lit):
    return [[rb(expk(n0+i*w+j,k,b),b) for j in range(w)] for i in range(h)]
def T(A):
    N=len(A); W=len(A[0])
    return {
     'transp':lambda i,j:A[j][i],
     'antiT':lambda i,j:A[N-1-j][W-1-i],
     'H_flipud':lambda i,j:A[N-1-i][j],
     'V_fliplr':lambda i,j:A[i][W-1-j],
     'rot90':lambda i,j:A[j][W-1-i],   # np.rot90 k=1: out[i][j]=A[j][N-1-i]
     'rot180':lambda i,j:A[N-1-i][W-1-j],
     'rot270':lambda i,j:A[N-1-j][i]}
def coinc(A):
    N=len(A); W=len(A[0]); out={}
    for name,f in T(A).items():
        if name in('transp','antiT','rot90','rot270') and N!=W: continue
        fails=[(i,j) for i in range(N) for j in range(W) if A[i][j]!=f(i,j)]
        out[name]=(1-len(fails)/(N*W),fails)
    return out
if __name__=="__main__":
    res={}
    for b in (8,10,12,16):
        for k in (1,2,3,4,5):
            A=mat(b,k,0,b*b,b*b); c=coinc(A); res[(b,k)]=A
            print(b,k,{n:(round(v[0]*100,4),len(v[1])) for n,v in c.items()})
            if k%2==0:
                for n,v in c.items():
                    if n!='transp': assert len(v[1])==2, (n,v[1][:5])
                print('  fallos refl_V:',[(i*b*b+j) for i,j in c['V_fliplr'][1]])
        print(' k3==k1?', res[(b,3)]==res[(b,1)])
