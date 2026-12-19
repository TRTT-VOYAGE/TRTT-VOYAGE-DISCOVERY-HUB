def reconcile_public_pending(registry_names, connected_names):
    if not isinstance(registry_names,list) or not isinstance(connected_names,list): raise ValueError('inputs must be lists')
    def norm(values,label):
        result={}
        for value in values:
            if not isinstance(value,str) or value.count('/')!=1: raise ValueError(label+' contains invalid owner/name')
            result[value.casefold()]=value
        return result
    registry=norm(registry_names,'registry'); connected=norm(connected_names,'connected')
    unknown=sorted((connected[k] for k in set(connected)-set(registry)),key=str.casefold)
    pending=[registry[k] for k in sorted(set(registry)-set(connected))]
    return {'pending':pending,'pending_count':len(pending),'connected_in_registry':len(set(registry)&set(connected)),'unknown_connected':unknown}
