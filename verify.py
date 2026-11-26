def ok(u,v,w):
    def bit(s,j): return (s>>j)&1 if 0<=j<4 else 0
    for j in range(4):
        if bit(v,j):
            d=bit(v,j-1)+bit(v,j+1)+bit(u,j)+bit(u,j+1)+bit(w,j)+bit(w,j-1)
            if d not in (3,6):return False
    return True
R=[(u,v) for u in range(16) for v in range(16)]
T={r:[(r[1],w) for w in range(16) if ok(*r,w)] for r in R}
def closure(seeds,edges):
    states=set(seeds);todo=list(states)
    for i in todo:
        for j in edges[i]:
            if j not in states:states.add(j);todo.append(j)
    return states
start={(0,v) for v in range(16)};final={r for r in R if ok(*r,0)}
reach=closure(start,T)
core=reach&closure(final,{j:[i for i in R if j in T[i]] for j in R})
S=sorted(core)
V=[[int(r in final) for r in S]]
for k in range(8):
    V.append([sum(V[-1][S.index(j)] for j in T[r] if j in core) for r in S])
q=[1,-1,0,0,-2,0,0,-1]
assert len(S)==10 and all(sum(q[j]*V[7-j][i] for j in range(8))==0 for i in range(len(S)))
a=[0]+[sum(v[i] for i,r in enumerate(S) if r in start) for v in V]
print(a)
p=[sum(q[j]*a[i-j] for j in range(min(i,7)+1)) for i in range(8)]
assert p==[0,1,0,2,2,0,1,1]
print("10 productive states; all vector residuals and GF numerator passed.")
