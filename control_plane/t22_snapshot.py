"""Build a public-safe T-22 control-plane snapshot from supplied evidence."""
def _aggregate(public_count, private_count):
    for name, value in (("public_count", public_count), ("private_count", private_count)):
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError(f"{name} must be a non-negative integer")
    return {"schema_version": "1.0.0", "public_count": public_count, "private_count": private_count,
            "total_count": public_count + private_count, "status": "RECONCILED",
            "private_disclosure": "COUNT_ONLY"}

def build_t22_snapshot(public_health_records, private_count, dependency_probe_count, confirmed_dependency_count):
    if not isinstance(public_health_records, list) or len(public_health_records) != 89:
        raise ValueError("exactly 89 public health records are required")
    if any(not isinstance(row, dict) or row.get("status") not in {"ACTIVE", "STALE", "ARCHIVED"} for row in public_health_records):
        raise ValueError("each public health record needs a valid status")
    for name, value in (("dependency_probe_count", dependency_probe_count), ("confirmed_dependency_count", confirmed_dependency_count)):
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError(f"{name} must be a non-negative integer")
    if confirmed_dependency_count > dependency_probe_count:
        raise ValueError("confirmed dependencies cannot exceed probes")
    health = {status: sum(row["status"] == status for row in public_health_records)
              for status in ("ACTIVE", "STALE", "ARCHIVED")}
    return {"schema_version": "1.0.0", "fleet": _aggregate(89, private_count),
            "public_health": health,
            "dependency_check": {"probes_executed": dependency_probe_count,
                                 "technical_edges_confirmed": confirmed_dependency_count},
            "private_lane_detail": "NOT_EXPORTED"}
