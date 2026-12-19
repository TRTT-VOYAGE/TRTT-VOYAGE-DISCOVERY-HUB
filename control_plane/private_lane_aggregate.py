"""Public-safe aggregate for the isolated private repository lane."""
ALLOWED_KEYS={"schema_version","public_count","private_count","total_count","status","private_disclosure"}
def build_public_aggregate(public_count:int,private_count:int)->dict:
    for name,value in (("public_count",public_count),("private_count",private_count)):
        if isinstance(value,bool) or not isinstance(value,int) or value<0: raise ValueError(f"{name} must be a non-negative integer")
    return {"schema_version":"1.0.0","public_count":public_count,"private_count":private_count,"total_count":public_count+private_count,"status":"RECONCILED","private_disclosure":"COUNT_ONLY"}
def validate_public_aggregate(payload:dict)->bool:
    if not isinstance(payload,dict) or set(payload)!=ALLOWED_KEYS:return False
    try: expected=build_public_aggregate(payload["public_count"],payload["private_count"])
    except (KeyError,ValueError):return False
    return payload==expected
