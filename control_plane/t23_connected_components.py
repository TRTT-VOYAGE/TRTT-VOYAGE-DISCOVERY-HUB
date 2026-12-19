def connected_components(nodes, edges):
 adjacency={n:set() for n in set(nodes)}
 for a,b in edges:
  if a not in adjacency or b not in adjacency: raise ValueError("unknown endpoint")
  adjacency[a].add(b); adjacency[b].add(a)
 seen=set(); groups=[]
 for start in sorted(adjacency):
  if start in seen: continue
  todo=[start]; seen.add(start); group=[]
  while todo:
   n=todo.pop(); group.append(n)
   for nxt in sorted(adjacency[n],reverse=True):
    if nxt not in seen: seen.add(nxt); todo.append(nxt)
  groups.append(sorted(group))
 return groups
