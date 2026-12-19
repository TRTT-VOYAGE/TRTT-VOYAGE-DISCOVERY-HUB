def materialize_graph_nodes(records):
    if not isinstance(records,list): raise ValueError('records must be a list')
    nodes={}
    for row in records:
        if not isinstance(row,dict) or row.get('visibility')!='PUBLIC': raise ValueError('public evidence records only')
        repo=row.get('repository'); evidence=row.get('evidence_id')
        if not isinstance(repo,str) or repo.count('/')!=1 or not isinstance(evidence,str) or not evidence: raise ValueError('repository and evidence_id required')
        key=repo.casefold(); node=nodes.setdefault(key,{'repository':repo,'visibility':'PUBLIC','evidence_ids':[]})
        if evidence in node['evidence_ids']: raise ValueError('duplicate evidence id for node')
        node['evidence_ids'].append(evidence)
    result=list(nodes.values())
    for node in result: node['evidence_ids'].sort()
    return sorted(result,key=lambda x:x['repository'].casefold())
