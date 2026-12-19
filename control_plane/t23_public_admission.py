def admission_decision(record):
 if not isinstance(record,dict): return {"eligible":False,"reason":"INVALID_RECORD"}
 if record.get("visibility")!="public": return {"eligible":False,"reason":"NON_PUBLIC"}
 if record.get("fork") is not False: return {"eligible":False,"reason":"FORK_OR_UNKNOWN_ORIGIN"}
 if record.get("archived") is True: return {"eligible":False,"reason":"ARCHIVED"}
 if not isinstance(record.get("full_name"),str) or record["full_name"].count("/")!=1: return {"eligible":False,"reason":"INVALID_IDENTITY"}
 return {"eligible":True,"reason":"PUBLIC_NON_FORK_CANDIDATE"}
