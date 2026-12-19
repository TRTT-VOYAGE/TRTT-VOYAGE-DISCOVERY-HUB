def evaluate_owner_approval(value):
 if not isinstance(value,dict): raise ValueError('review record must be object')
 approved=value.get('owner_approved'); actor=value.get('reviewer_role')
 if not isinstance(approved,bool) or actor not in ('OWNER','OTHER','UNKNOWN'): raise ValueError('approval and reviewer role required')
 return {'authorized':approved and actor=='OWNER','owner_merge_only':True}
