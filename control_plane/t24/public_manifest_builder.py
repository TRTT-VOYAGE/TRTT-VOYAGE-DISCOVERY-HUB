def build_public_manifest(records):
    if not isinstance(records,list): raise ValueError('records must be a list')
    seen=set(); entries=[]
    for row in records:
        if not isinstance(row,dict) or row.get('visibility')!='public' or row.get('private') is not False: raise ValueError('manifest accepts public records only')
        name=row.get('full_name')
        if not isinstance(name,str) or name.count('/')!=1: raise ValueError('full_name must be owner/name')
        if name.casefold() in seen: raise ValueError('duplicate repository')
        seen.add(name.casefold()); entries.append({'full_name':name,'default_branch':row.get('default_branch'),'repository_id':row.get('repository_id')})
    entries.sort(key=lambda x:x['full_name'].casefold())
    return {'schema_version':'1.0.0','scope':'public_non_fork_only','repositories':entries,'count':len(entries)}
