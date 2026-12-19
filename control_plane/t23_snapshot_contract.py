def validate_snapshot(snapshot):
 if not isinstance(snapshot,dict): return False
 if snapshot.get("schema_version")!="1.0.0": return False
 nodes,edges=snapshot.get("nodes"),snapshot.get("edges")
 if not isinstance(nodes,list) or not isinstance(edges,list): return False
 ids=[]
 for n in nodes:
  if not isinstance(n,dict) or not isinstance(n.get("id"),str): return False
  ids.append(n["id"])
 if len(ids)!=len(set(ids)): return False
 known=set(ids)
 for e in edges:
  if not isinstance(e,dict) or e.get("source") not in known or e.get("target") not in known: return False
 return True
