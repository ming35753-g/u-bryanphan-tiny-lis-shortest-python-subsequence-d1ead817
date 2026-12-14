from bisect import*;from glob import*
f,=glob('/input/*');a=map(int,open(f).read().split()).__next__
o=open('/output/'+f[7:-2]+'out','w')
for _ in[0]*a():
	d=[9e9]*9**5
	for _ in[0]*a():d[bisect(d,x-1)]=(x:=a())
	print(d.index(9e9),file=o)