def validate_node(node):
    required = {"id", "repository", "visibility", "evidence_status"}
    if not isinstance(node, dict) or not required.issubset(node): return False
    if not all(isinstance(node[k], str) and node[k].strip() for k in required): return False
    if node["visibility"] != "PUBLIC" or "/" not in node["repository"]: return False
    if node["evidence_status"] not in {"DISCOVERED","ASSERTED","INDEPENDENTLY_VERIFIED","ELIGIBLE","ONBOARDED","LIVE_VERIFIED"}: return False
    return node["id"] == node["repository"].lower()
