def retry_delay(attempt, retryable, max_attempts=3, base_seconds=2, cap_seconds=30):
 for value in (attempt,max_attempts,base_seconds,cap_seconds):
  if isinstance(value,bool) or not isinstance(value,int) or value<0: raise ValueError("retry parameters must be non-negative integers")
 if not isinstance(retryable,bool): raise ValueError("retryable must be boolean")
 if not retryable or attempt>=max_attempts: return None
 return min(cap_seconds,base_seconds*(2**attempt))
