from datetime import datetime,timezone
def classify_commit_recency(committed_at, *, now, active_days=90):
    if not isinstance(now,datetime) or now.tzinfo is None or now.utcoffset() is None: raise ValueError('now must be timezone-aware')
    if not isinstance(committed_at,str): raise ValueError('committed_at must be ISO text')
    try: stamp=datetime.fromisoformat(committed_at.replace('Z','+00:00'))
    except ValueError as exc: raise ValueError('committed_at invalid') from exc
    if stamp.tzinfo is None or stamp.utcoffset() is None: raise ValueError('committed_at timezone required')
    if isinstance(active_days,bool) or not isinstance(active_days,int) or active_days<1: raise ValueError('active_days must be positive')
    days=(now.astimezone(timezone.utc)-stamp.astimezone(timezone.utc)).total_seconds()/86400
    label='FUTURE_DATED' if days<0 else ('RECENT_COMMIT' if days<=active_days else 'NO_RECENT_COMMIT')
    return {'classification':label,'age_days':days,'health_claim':False}
