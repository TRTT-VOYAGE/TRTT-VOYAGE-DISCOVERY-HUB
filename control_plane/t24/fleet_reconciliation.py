"""Reconcile public registry count and private aggregate count without merging identities."""
def reconcile_fleet(public_count, private_count, *, expected_total=104):
    for label,value in (("public_count",public_count),("private_count",private_count)):
        if isinstance(value,bool) or not isinstance(value,int) or value<0: raise ValueError(f"{label} must be a non-negative integer")
    total=public_count+private_count
    return {"public_count":public_count,"private_count":private_count,"total":total,
            "expected_total":expected_total,"status":"RECONCILED" if total==expected_total else "MISMATCH",
            "private_identities_loaded":False}
