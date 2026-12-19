"""Validate a private fleet aggregate without accepting or emitting identities."""
def validate_private_aggregate(value, *, expected_count=15):
    if not isinstance(value,dict): raise ValueError("aggregate must be an object")
    if set(value)!={"private_count","evidence_basis","identities_included"}: raise ValueError("unexpected private aggregate fields")
    count=value["private_count"]
    if isinstance(count,bool) or not isinstance(count,int) or count!=expected_count: raise ValueError("private count does not match Owner-attested aggregate")
    if value["identities_included"] is not False: raise ValueError("private identities must remain excluded")
    if value["evidence_basis"]!="OWNER_ATTESTED_COUNT_ONLY": raise ValueError("private basis must remain Owner-attested")
    return {"private_count":count,"evidence_basis":value["evidence_basis"],"identities_included":False}
