def summarize_dependency_evidence(rows):
    if not isinstance(rows,list): raise ValueError('rows must be a list')
    counts={'ASSERTION_ONLY':0,'DIGEST_MATCH_RELATIONSHIP_UNVERIFIED':0,'EVIDENCE_BYTES_MISMATCH':0}
    for row in rows:
        if not isinstance(row,dict) or row.get('evidence_state') not in counts: raise ValueError('unsupported evidence_state')
        counts[row['evidence_state']]+=1
    return {'total':len(rows),'by_state':counts,'verified_relationships':0,'status':'REVIEW_REQUIRED' if rows else 'NO_ASSERTIONS'}
