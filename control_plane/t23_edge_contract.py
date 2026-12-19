KINDS = {"IMPORT","API_CLIENT","WORKFLOW_CALL","PACKAGE_MANIFEST","DEPLOYMENT_CONFIG","DOCUMENTARY_REFERENCE"}
def validate_edge(edge, known_nodes):
    if not isinstance(edge, dict): return False
    source,target,kind,ref = (edge.get(k) for k in ("source","target","kind","evidence_ref"))
    if not all(isinstance(x,str) and x.strip() for x in (source,target,kind,ref)): return False
    return source != target and source in known_nodes and target in known_nodes and kind in KINDS
