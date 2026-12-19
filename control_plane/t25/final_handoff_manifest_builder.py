def build_t25_handoff_manifest(value):
 if not isinstance(value,dict): raise ValueError('input must be object')
 required=('trigger','child_prs','open_count','merged_count','owner_review_required')
 if any(k not in value for k in required): raise ValueError('handoff fields missing')
 if not isinstance(value['child_prs'],list) or any(not isinstance(n,int) for n in value['child_prs']): raise ValueError('child PR numbers must be integer list')
 if value['open_count']+value['merged_count']!=len(value['child_prs']): raise ValueError('PR counts do not reconcile')
 return {'trigger':value['trigger'],'child_prs':value['child_prs'],'open_count':value['open_count'],'merged_count':value['merged_count'],'owner_review_required':bool(value['owner_review_required']),'assistant_merge_performed':False}
