ALLOWED=('full_name','repository_id','visibility','archived','fork','default_branch','language','pushed_at','latest_commit_sha','latest_commit_at','connection_status')
def project_public_fields(record):
    if not isinstance(record,dict): raise ValueError('record must be an object')
    if record.get('visibility')!='public' or record.get('private') is not False: raise ValueError('non-public record rejected')
    return {key:record[key] for key in ALLOWED if key in record}
