def calculate_connection_coverage(public_total, connected_names):
    if isinstance(public_total,bool) or not isinstance(public_total,int) or public_total<0: raise ValueError('public_total must be non-negative integer')
    if not isinstance(connected_names,list): raise ValueError('connected_names must be a list')
    names=set()
    for name in connected_names:
        if not isinstance(name,str) or name.count('/')!=1: raise ValueError('each connected name must be owner/name')
        names.add(name.casefold())
    connected=min(len(names),public_total)
    return {'public_total':public_total,'connected_unique':len(names),'connected_count':connected,'remaining':max(0,public_total-connected),'coverage_percent':round(100*connected/public_total,2) if public_total else 100.0,'technical_health_claim':False}
