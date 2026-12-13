import sys, subprocess, shutil
D='/tmp/claude-1000/s/342753609323/scratchpad/verif-hr/copia2'
F=D+'/scripts/p19_fallo_1183.py'
orig=open(F).read()
muts={
 'M1_condicion_gamma':('factores(g).get(p, 0) % orden(p, L) == orden(p, L) - 1','factores(g).get(p, 0) % orden(p, L) == 0'),
 'M2_valor_racional_sin_producto':('prod *= Fraction(p - 1, p)','prod *= Fraction(1)'),
 'M3_kappa':('return (p - 1) * (p + 1) ** 2 * pow(p, -1, q) % q','return (p - 1) * (p + 1) * pow(p, -1, q) % q'),
 'M4_ldg_fbar':('w = emb(h_exacto(lp, pow(f, -1, lp) * s % lp), e)','w = emb(h_exacto(lp, f * s % lp), e)'),
 'M5_sin_guarda_familias':('    _guarda(m)\n    out = []\n    for g in divisores(m):\n        n0 = m // g\n        for h in divisores(n0):','    out = []\n    for g in divisores(m):\n        n0 = m // g\n        for h in divisores(n0):'),
 'M6_racional_si_K_no_trivial':('rac = (L - 1) in K','rac = len(K) > 1'),
 'M7_orden_ge1':('and orden(p, L) >= 2','and orden(p, L) >= 1'),
 'M8_alpha_ge0':('and factores(n0).get(p, 0) >= 1','and factores(n0).get(p, 0) >= 0'),
 'M9_sin_guarda_valor_racional':('    _guarda(m)\n    return _valor_racional(m, g, t)','    return _valor_racional(m, g, t)'),
 'M10_A_mal_en_valores_HR':('v += Fraction(-mu(L), 2 * L) * prod','v += Fraction(-mu(L), 2 * L) * prod * (1 if L < 7 else 2)'),
 'M11_mu_L_signo':('v += Fraction(-phi(n), 2 * n)','v += Fraction(phi(n), 2 * n)'),
}
try:
    for k,(a,b) in muts.items():
        assert orig.count(a)>=1, k
        open(F,'w').write(orig.replace(a,b,1))
        r=subprocess.run(['/home/dnllns/proyectos/B10_clustering/.venv/bin/pytest','-q','-p','no:cacheprovider','-x','scripts/test_p19_fallo_1183.py'],cwd=D,capture_output=True,text=True,env={'PYTHONDONTWRITEBYTECODE':'1','PATH':'/usr/bin:/bin'})
        print(k, '->', r.stdout.strip().splitlines()[-1])
finally:
    open(F,'w').write(orig)
