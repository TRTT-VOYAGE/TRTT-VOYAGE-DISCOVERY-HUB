def aggregate_graph_degrees(nodes, edges):
    if not isinstance(nodes,list) or not isinstance(edges,list): raise ValueError('nodes and edges must be lists')
    names={n.casefold():n for n in nodes if isinstance(n,str) and n.count('/')==1}
    if len(names)!=len(nodes): raise ValueError('invalid or duplicate node names')
    result={k:{'repository':v,'in_degree':0,'out_degree':0} for k,v in names.items()}
    for edge in edges:
        if not isinstance(edge,dict): raise ValueError('edge must be an object')
        a,b=edge.get('source','').casefold(),edge.get('target','').casefold()
        if a not in result or b not in result: raise ValueError('edge endpoint missing')
        result[a]['out_degree']+=1; result[b]['in_degree']+=1
    return sorted(result.values(),key=lambda x:x['repository'].casefold())
