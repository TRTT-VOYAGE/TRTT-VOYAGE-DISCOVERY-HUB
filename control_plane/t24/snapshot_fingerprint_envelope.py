import hashlib,json
def fingerprint_graph_snapshot(snapshot):
    if not isinstance(snapshot,dict) or snapshot.get('public_lane_only') is not True: raise ValueError('public graph snapshot required')
    if not isinstance(snapshot.get('nodes'),list) or not isinstance(snapshot.get('edges'),list): raise ValueError('nodes and edges must be lists')
    raw=json.dumps(snapshot,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode('utf-8')
    return {'algorithm':'SHA-256','digest':hashlib.sha256(raw).hexdigest(),'authenticity_proof':False,'node_count':len(snapshot['nodes']),'edge_count':len(snapshot['edges'])}
