def aggregate_job_outcomes(value):
 allowed={'SUCCESS','FAILURE','CANCELLED','SKIPPED','IN_PROGRESS'}
 if not isinstance(value,list) or any(x not in allowed for x in value): raise ValueError('unsupported job outcome')
 counts={k:value.count(k) for k in sorted(allowed)}
 return {'total':len(value),'counts':counts,'all_success':bool(value) and counts['SUCCESS']==len(value)}
