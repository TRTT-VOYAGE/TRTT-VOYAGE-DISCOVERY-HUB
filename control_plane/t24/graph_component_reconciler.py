def connected_components(nodes, edges):
    if not isinstance(nodes,list) or not isinstance(edges,list): raise ValueError('nodes and edges must be lists')
    names={}
    for n in nodes:
        if not isinstance(n,str) or n.count('/')!=1: raise ValueError('nodes must be owner/name')
        names[n.casefold()]=n
    parent={k:k for k in names}
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    for e in edges:
        if not isinstance(e,dict): raise ValueError('edge must be an object')
        a,b=e.get('source','').casefold(),e.get('target','').casefold()
        if a not in parent or b not in parent: raise ValueError('edge endpoint absent from node set')
        ra,rb=find(a),find(b)
        if ra!=rb: parent[max(ra,rb)]=min(ra,rb)
    groups={}
    for key in sorted(parent): groups.setdefault(find(key),[]).append(names[key])
    return sorted([sorted(v,key=str.casefold) for v in groups.values()],key=lambda v:v[0].casefold())
