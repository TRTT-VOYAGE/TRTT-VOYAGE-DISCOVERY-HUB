def dependency_degree(nodes, edges):
 degree={n:{"in":0,"out":0,"total":0} for n in set(nodes)}
 for a,b in edges:
  if a not in degree or b not in degree: raise ValueError("unknown edge endpoint")
  degree[a]["out"]+=1; degree[b]["in"]+=1
 for item in degree.values(): item["total"]=item["in"]+item["out"]
 return {n:degree[n] for n in sorted(degree)}
