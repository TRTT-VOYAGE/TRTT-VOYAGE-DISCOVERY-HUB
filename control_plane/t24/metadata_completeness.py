FIELDS=('repository_id','visibility','default_branch','archived','language','pushed_at','latest_commit_sha','latest_commit_at')
def score_metadata_completeness(record):
    if not isinstance(record,dict): raise ValueError('record must be an object')
    present=[key for key in FIELDS if record.get(key) is not None and record.get(key)!='']
    missing=[key for key in FIELDS if key not in present]
    return {'fields_expected':len(FIELDS),'fields_present':len(present),'missing_fields':missing,'coverage_percent':round(100*len(present)/len(FIELDS),2),'operational_readiness_assessed':False}
