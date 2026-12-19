STATES={"DRAFT","ACTIVE","PAUSED","RETIRED"}
def validate_registry(entries):
 if not isinstance(entries,list): return False
 seen=set()
 for item in entries:
  if not isinstance(item,dict): return False
  key,state,scope=(item.get(k) for k in ("trigger_id","state","scope"))
  if not isinstance(key,str) or not key.strip() or key in seen: return False
  if state not in STATES or not isinstance(scope,str) or not scope.strip(): return False
  seen.add(key)
 return True
