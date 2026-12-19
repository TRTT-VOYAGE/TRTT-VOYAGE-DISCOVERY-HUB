FORBIDDEN=('repository','full_name','repository_id','url','clone_url','html_url','metadata','commit_sha','code')
def redact_private_lane(value):
    if not isinstance(value,dict): raise ValueError('private lane must be an object')
    count=value.get('private_count')
    if isinstance(count,bool) or not isinstance(count,int) or count<0: raise ValueError('private_count must be non-negative integer')
    return {'private_count':count,'evidence_basis':'OWNER_ATTESTED_COUNT_ONLY','identities_included':False,'private_lane_status':'NOT_TESTED'}
