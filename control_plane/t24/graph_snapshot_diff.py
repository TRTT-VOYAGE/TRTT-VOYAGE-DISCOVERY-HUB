def diff_graph_snapshots(before, after):
    for value in (before,after):
        if not isinstance(value,dict) or value.get('public_lane_only') is not True: raise ValueError('public graph snapshots required')
    def index(snapshot,field):
        rows=snapshot.get(field)
        if not isinstance(rows,list): raise ValueError(field+' must be a list')
        result={}
        for row in rows:
            if not isinstance(row,dict): raise ValueError('snapshot row must be an object')
            key=row.get('repository') if field=='nodes' else row.get('edge_id')
            if not isinstance(key,str) or not key: raise ValueError('stable row key required')
            if key in result: raise ValueError('duplicate stable row key')
            result[key]=row
        return result
    oldn,newn=index(before,'nodes'),index(after,'nodes'); olde,newe=index(before,'edges'),index(after,'edges')
    return {'nodes_added':sorted(set(newn)-set(oldn)),'nodes_removed':sorted(set(oldn)-set(newn)),'edges_added':sorted(set(newe)-set(olde)),'edges_removed':sorted(set(olde)-set(newe)),'relationship_verification_performed':False}
