import re,sys
t=open(sys.argv[1]).read()
rows=[list(map(int,re.findall(r'\d+',l))) for l in t.splitlines() if re.match(r'^\|\s*\d+\s*\|\|',l)]
rows=[r for r in rows if len(r)==10]
d=rows[:10]; p=rows[10:18]
inv_sec=t[t.find('inv(\'\'j\'\')'):]
inv=[int(x) for x in re.findall(r'^\|\s*(\d)\s*$',inv_sec,re.M)[:10]]
src=open('/home/dnllns/proyectos/B10_clustering/scripts/p15_digitos_control.py').read()
VD=eval(re.search(r'_VD = (\[.*?\n\])',src,re.S).group(1)); VP=eval(re.search(r'_VP = (\[.*?\n\])',src,re.S).group(1)); VI=eval(re.search(r'_VINV = (\[.*?\])',src).group(1))
print(len(d),len(p),len(inv))
print('d celdas distintas', sum(a!=b for x,y in zip(d,VD) for a,b in zip(x,y)), 'de', 100)
print('p celdas distintas', sum(a!=b for x,y in zip(p,VP) for a,b in zip(x,y)), 'de', 80)
print('inv', inv, inv==VI)
