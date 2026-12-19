import hashlib,json
def fingerprint_registry(records):
 if not isinstance(records,list): raise ValueError("records must be a list")
 canonical=json.dumps(records,sort_keys=True,separators=(",",":"),ensure_ascii=False)
 return hashlib.sha256(canonical.encode("utf-8")).hexdigest()
