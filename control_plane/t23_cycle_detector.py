def find_cycle(nodes, edges):
    graph={n:[] for n in nodes}
    for a,b in edges:
        if a in graph and b in graph: graph[a].append(b)
    state={}; stack=[]; found=[]
    def visit(n):
        state[n]=1; stack.append(n)
        for nxt in sorted(graph[n]):
            if state.get(nxt,0)==0:
                if visit(nxt): return True
            elif state[nxt]==1:
                found.extend(stack[stack.index(nxt):]+[nxt]); return True
        stack.pop(); state[n]=2; return False
    for n in sorted(graph):
        if state.get(n,0)==0 and visit(n): break
    return found
