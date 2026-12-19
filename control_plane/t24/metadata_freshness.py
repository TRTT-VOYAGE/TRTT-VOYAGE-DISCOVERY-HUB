from datetime import datetime, timezone
def classify_metadata_freshness(observed_at, *, now, max_age_hours=24):
    if not isinstance(now,datetime) or now.tzinfo is None or now.utcoffset() is None: raise ValueError('now must be timezone-aware')
    if not isinstance(observed_at,str): raise ValueError('observed_at must be ISO datetime text')
    try: stamp=datetime.fromisoformat(observed_at.replace('Z','+00:00'))
    except ValueError as exc: raise ValueError('observed_at is invalid') from exc
    if stamp.tzinfo is None or stamp.utcoffset() is None: raise ValueError('observed_at must include timezone')
    if isinstance(max_age_hours,bool) or not isinstance(max_age_hours,int) or max_age_hours<1: raise ValueError('max_age_hours must be positive')
    age=(now.astimezone(timezone.utc)-stamp.astimezone(timezone.utc)).total_seconds()
    if age<0: return {'freshness':'FUTURE_DATED','age_seconds':age}
    return {'freshness':'FRESH' if age<=max_age_hours*3600 else 'STALE','age_seconds':age}
