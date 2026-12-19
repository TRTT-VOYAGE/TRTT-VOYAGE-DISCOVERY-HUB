def classify_retry_outcome(value):
 allowed={'SUCCESS','RETRYABLE_FAILURE','PERMANENT_FAILURE','ATTEMPTS_EXHAUSTED'}
 if value not in allowed: raise ValueError('unsupported retry outcome')
 return {'outcome':value,'retry_allowed':value=='RETRYABLE_FAILURE'}
