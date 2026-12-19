STATUSES=("ACTIVE","STALE","ARCHIVED","UNKNOWN")
def summarize_health(records):
 counts={s:0 for s in STATUSES}
 seen=set()
 for row in records:
  if not isinstance(row,dict): raise ValueError("record must be object")
  name=row.get("full_name"); status=row.get("status","UNKNOWN")
  if not isinstance(name,str) or not name.strip() or name.casefold() in seen: raise ValueError("invalid or duplicate repository identity")
  if status not in STATUSES: raise ValueError("unknown health status")
  seen.add(name.casefold()); counts[status]+=1
 return {"total":len(seen),"counts":counts}
