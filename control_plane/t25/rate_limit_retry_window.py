def calculate_rate_limit_wait(value):
 if not isinstance(value,dict): raise ValueError('input must be object')
 remaining=value.get('remaining'); reset=value.get('reset_epoch'); now=value.get('now_epoch')
 if any(isinstance(x,bool) or not isinstance(x,int) or x<0 for x in (remaining,reset,now)): raise ValueError('integer rate limit values required')
 if remaining>0: return 0
 return max(0,reset-now)
