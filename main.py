import os
from bisect import*
n=os.listdir(os.getenv("MAKEFUN_INPUT_DIR","/input"))[0]
d=map(int,open(os.getenv("MAKEFUN_INPUT_DIR","/input")+"/"+n).read().split())
s=""
for _ in[0]*next(d):
 a=[]
 for _ in[0]*next(d):
  j=bisect_left(a,x:=next(d));a[j:j+1]=[x]
 s+=str(len(a))+"\n"
open(os.getenv("MAKEFUN_OUTPUT_DIR","/output")+"/"+n[:-2]+"out","w").write(s)
