import hashlib, json
def event_digest(event, previous_digest="GENESIS"):
 if not isinstance(event,dict): raise ValueError("event must be object")
 canonical=json.dumps(event,sort_keys=True,separators=(",",":"),ensure_ascii=False)
 return hashlib.sha256((previous_digest+"\n"+canonical).encode("utf-8")).hexdigest()
def verify_chain(events):
 previous="GENESIS"
 for row in events:
  if not isinstance(row,dict) or "event" not in row or "digest" not in row: return False
  expected=event_digest(row["event"],previous)
  if row["digest"]!=expected: return False
  previous=expected
 return True
