import csv
AL="0123456789abcdefghijklmnopqrstuvwxyz"
def tostr(n,b):
    if n==0: return "0"
    s=[]
    while n: n,d=divmod(n,b); s.append(AL[d])
    return "".join(reversed(s))
def P(n,b):
    p=1
    for c in tostr(n,b): p*=AL.index(c)
    return p
def R(x,b): return 0 if x==0 else 1+(x-1)%(b-1)
res={}
for b in range(3,17):
    m=b-1
    M=[[R(P(i*b+j,b),b) for j in range(b)] for i in range(b)]
    T=[[[R(P(a*b*b+c*b+e,b),b) for e in range(b)] for c in range(b)] for a in range(b)]
    da=sum(M[i][j]!=(R(i*j,b) if i>=1 else R(j,b)) for i in range(b) for j in range(b))
    db=sum(T[a][c][e]!=(R(a*c*e,b) if a>=1 else (R(c*e,b) if c>=1 else R(e,b))) for a in range(b) for c in range(b) for e in range(b))
    dd1=sum(M[m-i][j]!=M[i][m-j] for i in range(1,m) for j in range(1,m))
    dd2=sum(M[m][j]!=m for j in range(b)); dd2b=sum(M[m][j]!=m for j in range(1,b))
    c4=sum(M[i][j]!=M[j][i] for i in range(b) for j in range(b)); c4b=sum(M[i][j]!=M[j][i] for i in range(1,b) for j in range(1,b))
    out=dict(a=da,b=db,d1=dd1,d2=dd2,d2_j1=dd2b,c4=c4,c4_blq=c4b,M01=M[0][1],M10=M[1][0],Mm0=M[m][0])
    if b==10:
        out['c1']=sum(M[9][j]!=9 for j in range(1,10))
        out['c2']=sum(M[r][j] not in (3,6,9) for r in (3,6) for j in range(1,10))
        out['c3']=sum(M[9-i][j]!=M[i][9-j] for i in range(1,9) for j in range(1,9))
    res[b]=out
    if b in (3,7,10,13) or True: print(b,out)
# comparar con CSV del proyecto
rows=list(csv.DictReader(open('/home/dnllns/proyectos/B10_clustering/datos/p7_h11.csv')))
key={'a_matriz':'a','b_cubo':'b','d1_reflexion':'d1','d2_fila_m_constante':'d2','d2_info_fila_m_j1..m':'d2_j1','c1_fila9_bloque':'c1','c2_filas3y6_bloque':'c2','c3_reflexion':'c3','c4_simetrica_todo_bxb':'c4','c4_info_bloque_1..9':'c4_blq'}
bad=[(r['b'],r['apartado'],r['discrepancias'],res[int(r['b'])][key[r['apartado']]]) for r in rows if int(r['discrepancias'])!=res[int(r['b'])][key[r['apartado']]]]
print('filas csv',len(rows),'discrepancias con csv:',bad)
