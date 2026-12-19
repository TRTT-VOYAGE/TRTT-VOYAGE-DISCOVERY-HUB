def materialize_dependency_edges(assertions, known_nodes):
    if not isinstance(assertions,list) or not isinstance(known_nodes,list): raise ValueError('assertions and known_nodes must be lists')
    nodes={x.casefold() for x in known_nodes if isinstance(x,str)}; edges=[]; seen=set()
    for row in assertions:
        if not isinstance(row,dict): raise ValueError('assertion must be an object')
        source,target,ref=row.get('source'),row.get('target'),row.get('evidence_ref')
        if not all(isinstance(x,str) for x in (source,target,ref)) or not ref.startswith('source:'): raise ValueError('source, target and source-relative evidence_ref required')
        if source.casefold() not in nodes or target.casefold() not in nodes: raise ValueError('edge endpoints must exist')
        if source.casefold()==target.casefold(): raise ValueError('self edge rejected')
        key=(source.casefold(),target.casefold(),ref)
        if key in seen: raise ValueError('duplicate edge assertion')
        seen.add(key); edges.append({'source':source,'target':target,'evidence_ref':ref,'claim_status':'ASSERTED','verification_status':'NOT_TESTED'})
    return sorted(edges,key=lambda x:(x['source'].casefold(),x['target'].casefold(),x['evidence_ref']))
