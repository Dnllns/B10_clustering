\\ Vía PARI/GP independiente. OJO: digits(0,b) = [] en PARI; aquí rep(0) = [0] y P(0) = 0.
rep(x,b) = if(x==0, [0], digits(x,b));
rbp(n,b) = my(s=vecsum(rep(n,b))); while(s>b-1, s=vecsum(rep(s,b))); s;
expk(n,k,b) = my(v=[]); foreach(rep(n,b), d, v=concat(v, rep(d^k,b))); fromdigits(v,b);
P(c,b) = vecprod(rep(c,b));
\\ parte (a): devuelve [v1, v2]
parta(b,k) = {
  my(m=b-1, W=b^2, K=(2*sum(d=0,b-1,d^k))%m, R1=matrix(W,W), v1=0, v2=0, s, T);
  for(P=0,W-1, for(Q=0,W-1,
     my(c=P*W+Q); s=0;
     for(i=0,b-1, for(j=0,b-1, s+=rbp(expk(c*b^2+i*b+j,k,b),b)));
     R1[P+1,Q+1]=rbp(s,b);
     T=rbp(expk(c,k,b),b);
     if((R1[P+1,Q+1]-T-K)%m!=0, v1++)));
  for(P=0,b-1, for(Q=0,b-1,
     s=0; for(i=0,b-1, for(j=0,b-1, s+=rbp(R1[P*b+i+1,Q*b+j+1],b)));
     T=rbp(expk(P*b+Q,k,b),b);
     if((rbp(s,b)-T-2*K)%m!=0, v2++)));
  [v1,v2]
}
\\ parte (d): recuentos de cajas
partd(b) = {
  my(n=b^3, E=matrix(n,n,i,j, P((i-1)*n+(j-1),b)!=0), res=vector(3), sc=[1,b,b^2]);
  for(t=1,3, my(s=sc[t], cnt=0);
    for(I=0,n/s-1, for(J=0,n/s-1, my(f=0);
      for(i=I*s+1,I*s+s, for(j=J*s+1,J*s+s, if(E[i,j], f=1; break(2))));
      cnt+=f));
    res[t]=cnt);
  res
}
form(b) = my(m=b-1); [(m+m^2+m^3)*(m^3+1), (m+m^2)*m^2+1+m+m^2, m^2+b];
{
  foreach([4,5,6,7], b, for(k=1,3, print("a b=",b," k=",k," ", parta(b,k))));
  foreach([4,5,6,7,8,9], b, my(r=partd(b)); print("d b=",b," ", r, " formula=", form(b), " igual=", r==form(b)));
}
quit
