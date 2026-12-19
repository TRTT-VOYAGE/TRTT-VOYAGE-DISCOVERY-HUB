def classify_dependency_evidence(edge, *, digest_state=None):
    if not isinstance(edge,dict): raise ValueError('edge must be an object')
    ref=edge.get('evidence_ref')
    if not isinstance(ref,str) or not ref.startswith('source:'): raise ValueError('source-relative evidence_ref required')
    if digest_state not in (None,'MATCH','MISMATCH','NOT_SUPPLIED'): raise ValueError('unsupported digest state')
    if digest_state=='MISMATCH': state='EVIDENCE_BYTES_MISMATCH'
    elif digest_state=='MATCH': state='DIGEST_MATCH_RELATIONSHIP_UNVERIFIED'
    else: state='ASSERTION_ONLY'
    return {'source':edge.get('source'),'target':edge.get('target'),'evidence_state':state,'relationship_verified':False,'claim_status':'ASSERTED'}
