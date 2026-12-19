def topological_order(nodes, edges):
    incoming={n:0 for n in set(nodes)}; outgoing={n:set() for n in incoming}
    for a,b in edges:
        if a not in incoming or b not in incoming: raise ValueError("unknown edge endpoint")
        if b not in outgoing[a]: outgoing[a].add(b); incoming[b]+=1
    ready=sorted(n for n,d in incoming.items() if d==0); result=[]
    while ready:
        n=ready.pop(0); result.append(n)
        for nxt in sorted(outgoing[n]):
            incoming[nxt]-=1
            if incoming[nxt]==0: ready.append(nxt); ready.sort()
    if len(result)!=len(incoming): raise ValueError("cycle detected")
    return result
