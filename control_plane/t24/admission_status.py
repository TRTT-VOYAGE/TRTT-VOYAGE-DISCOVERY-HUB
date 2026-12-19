def classify_public_admission(record):
    if not isinstance(record,dict): raise ValueError('record must be an object')
    if record.get('visibility')!='public' or record.get('private') is not False: return {'status':'REJECTED_NON_PUBLIC','eligible':False}
    if record.get('fork') is not False: return {'status':'REVIEW_FORK_OR_UNKNOWN','eligible':False}
    if record.get('archived') is True: return {'status':'REVIEW_ARCHIVED','eligible':False}
    if record.get('archived') is not False: return {'status':'REVIEW_ARCHIVE_UNKNOWN','eligible':False}
    required=('repository_id','default_branch','latest_commit_sha','latest_commit_at')
    if any(record.get(k) in (None,'') for k in required): return {'status':'INCOMPLETE_METADATA','eligible':False}
    return {'status':'PUBLIC_METADATA_ELIGIBLE_FOR_OWNER_REVIEW','eligible':True}
