ALLOWED={"full_name","visibility","archived","language","default_branch","pushed_at","evidence_status"}
def sanitize_public_record(record):
 if not isinstance(record,dict): raise ValueError("record must be object")
 if record.get("visibility")!="public": raise ValueError("non-public record rejected")
 return {key:record[key] for key in sorted(ALLOWED) if key in record}
def validate_public_record(record):
 if not isinstance(record,dict) or set(record)-ALLOWED: return False
 return record.get("visibility")=="public"
