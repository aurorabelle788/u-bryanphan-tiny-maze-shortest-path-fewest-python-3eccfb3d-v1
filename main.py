from glob import*
f,=glob('/input/*')
t=iter(open(f).read().split()[1:])
w=open('/output/'+f[7:-3]+'.out','w')
for x in t:
	c=int(next(t))+2
	g='#'*c+''.join('#'+next(t)+'#'for x in range(int(x)))+'#'*c
	e=g.find('E');q={g.find('S')};v={*q};d=0
	while q:
		q={p+k for p in q for k in(1,-1,c,-c)if g[p+k]>'#'}-v;v|=q;d+=1
		if e in q:break
	print(d*(e in q)or-1,file=w)