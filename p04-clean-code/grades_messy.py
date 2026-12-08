import os, sys
import math
# grade stuff
def a(l):
  t=0
  for i in range(len(l)): t=t+l[i]
  if len(l)==0: return 0
  return t/len(l)
def dl(l):
    if l==None or len(l)<2: return list(l or [])
    m=l[0]
    for x in l:
        if x<m: m=x
    l2=[]
    removed=False
    for x in l:
        if x==m and removed==False:
            removed=True
            continue
        l2.append(x)
    return l2
def LG(n):
    if n>=90: return "A"
    else:
        if n>=80: return "B"
        else:
            if n>=70: return "C"
            else:
                if n>=60: return "D"
                else: return "F"
def rep(nm,l,d=True):
    unused = 5
    if d==True: l=dl(l)
    av=a(l)
    av=round(av,1)
    return nm+": "+str(av)+" ("+LG(av)+")"
def stuff(d):
    # d is dict name->scores
    res={}
    tot=0
    cnt=0
    hi=None
    hiname=None
    for k in d:
        sc=dl(d[k])
        av=a(sc)
        tot=tot+av
        cnt=cnt+1
        if hi==None or av>hi:
            hi=av
            hiname=k
    try:
        res["class_average"]=round(tot/cnt,1)
    except:
        res["class_average"]=0
    res["top_student"]=hiname
    res["letter_counts"]={}
    for k in d:
        g=LG(a(dl(d[k])))
        if not g in res["letter_counts"]: res["letter_counts"][g]=0
        res["letter_counts"][g]+=1
    return res
f = lambda x: x*2
if __name__=="__main__":
    data={"Ana":[88,92,79,95],"Ben":[72,65,80,70],"Cy":[95,98,100,91],"Dee":[55,62,58,70]}
    for k in data: print(rep(k,data[k]))
    print(stuff(data))
