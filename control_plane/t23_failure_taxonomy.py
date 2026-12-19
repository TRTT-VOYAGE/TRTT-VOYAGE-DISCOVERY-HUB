CATEGORIES={"AUTHENTICATION","NOT_FOUND","RATE_LIMIT","NETWORK","SCHEMA","STALE_EVIDENCE","POLICY_BLOCK","UNKNOWN"}
def classify_failure(error_code, message=""):
 code=str(error_code).upper()
 mapping={"401":"AUTHENTICATION","403":"POLICY_BLOCK","404":"NOT_FOUND","429":"RATE_LIMIT","TIMEOUT":"NETWORK","CONNECTION":"NETWORK","SCHEMA":"SCHEMA","STALE":"STALE_EVIDENCE"}
 category=mapping.get(code,"UNKNOWN")
 return {"category":category,"retryable":category in {"RATE_LIMIT","NETWORK"},"source_code":code,"message_present":bool(message)}
