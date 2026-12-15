import random,unicodedata,re,sys,collections
pt="Dès que l'Impératrice sera arrivée j'entamerai l'affaire de la triple alliance et je me flatte que l'Ambassadeur de Suède y contribuera présentement tout ce qu'il pourra le Comte Woronzow paroit de son coté etre bien disposé pour cette alliance cependant je ne puis jusqu'ici assurer rien de positif sur la reussite de cette affaire"
s=''.join(c for c in unicodedata.normalize('NFD',pt.lower()) if c.isalpha())
b=[t.rstrip('e') for t in open('berlin_b1.txt').read().split()]
g=[t for t in b if not (len(t)==4 and t.startswith('3'))]
N=len(g); L=len(s)
rep=collections.defaultdict(list)
for i,t in enumerate(g): rep[t].append(i)
pairs=[(p[a],p[c]) for p in rep.values() if len(p)>1 for a in range(len(p)) for c in range(a+1,len(p))]
def pieces(cut): return [s[cut[i]:cut[i+1]] for i in range(N)]
def score(cut):
    P=pieces(cut); sc=0
    for i,j in pairs: sc+= 10 if P[i]==P[j] else 0
    for p in P: sc-= 0.3*abs(len(p)-1.7)
    return sc
best=None
for run in range(int(sys.argv[1])):
    random.seed(run)
    cut=[0]+sorted(random.sample(range(1,L),N-1))+[L]
    sc=score(cut); T=3.0
    for it in range(60000):
        k=random.randint(1,N-1); old=cut[k]
        lo,hi=cut[k-1]+1,cut[k+1]-1
        if lo>hi: continue
        cut[k]=random.randint(lo,hi); ns=score(cut)
        if ns>=sc or random.random()<pow(2.718,(ns-sc)/T): sc=ns
        else: cut[k]=old
        T=max(0.05,T*0.9999)
    P=pieces(cut); ok=[(g[i],P[i]) for i,j in pairs if P[i]==P[j]]
    print(run,round(sc,1),len(ok),'/',len(pairs),sorted(set(ok)))
