from datetime import datetime, timedelta, timezone
def evaluate_freshness(observed_at, now, max_age_days):
 def parse(v):
  d=datetime.fromisoformat(v.replace("Z","+00:00"))
  if d.tzinfo is None: raise ValueError("timezone required")
  return d.astimezone(timezone.utc)
 if isinstance(max_age_days,bool) or not isinstance(max_age_days,int) or max_age_days<0: raise ValueError("invalid max_age_days")
 age=parse(now)-parse(observed_at)
 if age.total_seconds()<0: return "FUTURE_TIMESTAMP"
 return "FRESH" if age<=timedelta(days=max_age_days) else "STALE"
