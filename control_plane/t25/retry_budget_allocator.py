def allocate_retry_budget(value):
 if not isinstance(value,dict): raise ValueError('input must be object')
 total=value.get('budget'); jobs=value.get('jobs')
 if isinstance(total,bool) or not isinstance(total,int) or total<0 or not isinstance(jobs,list) or not jobs: raise ValueError('positive budget and jobs required')
 if any(not isinstance(x,str) or not x for x in jobs) or len(set(jobs))!=len(jobs): raise ValueError('unique job names required')
 each,extra=divmod(total,len(jobs))
 return {job:each+(1 if i<extra else 0) for i,job in enumerate(sorted(jobs))}
