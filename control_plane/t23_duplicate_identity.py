def duplicate_repository_ids(records):
 seen=set(); duplicates=set()
 for row in records:
  if not isinstance(row,dict): raise ValueError("record must be object")
  name=row.get("full_name")
  if not isinstance(name,str) or name.count("/")!=1: raise ValueError("full_name must be owner/name")
  key=name.casefold()
  if key in seen: duplicates.add(key)
  seen.add(key)
 return sorted(duplicates)
