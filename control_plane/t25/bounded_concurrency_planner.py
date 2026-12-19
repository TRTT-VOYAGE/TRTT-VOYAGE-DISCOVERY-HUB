def plan_bounded_concurrency(value):
 if not isinstance(value,dict): raise ValueError('input must be object')
 count=value.get('tasks'); requested=value.get('requested',4); maximum=value.get('maximum',8)
 if any(isinstance(x,bool) or not isinstance(x,int) or x<0 for x in (count,requested,maximum)) or maximum<1: raise ValueError('invalid concurrency values')
 return {'workers':min(count,requested,maximum),'tasks':count,'bounded':True}
