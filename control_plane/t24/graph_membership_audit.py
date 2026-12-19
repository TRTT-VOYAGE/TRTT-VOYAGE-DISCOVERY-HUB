def audit_graph_membership(nodes, edges):
    if not isinstance(nodes,list) or not isinstance(edges,list): raise ValueError('nodes and edges must be lists')
    names=[]
    for node in nodes:
        if not isinstance(node,dict) or not isinstance(node.get('repository'),str): raise ValueError('invalid graph node')
        names.append(node['repository'].casefold())
    if len(set(names))!=len(names): raise ValueError('duplicate graph node')
    known=set(names); missing=[]
    for i,edge in enumerate(edges):
        if not isinstance(edge,dict): raise ValueError('invalid graph edge')
        for field in ('source','target'):
            if not isinstance(edge.get(field),str): raise ValueError('edge endpoint missing')
            if edge[field].casefold() not in known: missing.append({'edge_index':i,'endpoint':field,'repository':edge[field]})
    return {'nodes':len(nodes),'edges':len(edges),'missing_endpoints':missing,'valid':not missing}
