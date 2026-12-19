def diff_graphs(before, after):
 def index(rows):
  result={}
  for row in rows:
   key=row.get("id") if isinstance(row,dict) else None
   if not isinstance(key,str) or not key or key in result: raise ValueError("invalid or duplicate graph item id")
   result[key]=row
  return result
 a=index(before); b=index(after)
 return {"added":sorted(set(b)-set(a)),"removed":sorted(set(a)-set(b)),"changed":sorted(k for k in set(a)&set(b) if a[k]!=b[k])}
