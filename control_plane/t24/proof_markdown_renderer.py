def render_proof_markdown(metrics):
    if not isinstance(metrics,dict): raise ValueError('metrics must be an object')
    required=('total','expected_total','public_registered','public_connected','public_pending','private_count_only','not_yet_proven')
    if any(k not in metrics for k in required): raise ValueError('proof metrics incomplete')
    if metrics.get('private_identity_disclosed') is not False: raise ValueError('private identity disclosure must remain false')
    rows=[('# Spider Web — PROOF-104',''),('',''),('| Measure | Result |','|---|---:|'),('| Total | {}/{} |'.format(metrics['total'],metrics['expected_total']),'|'),('| Public registered | {} |'.format(metrics['public_registered']),'|'),('| Public metadata-connected | {} |'.format(metrics['public_connected']),'|'),('| Public pending | {} |'.format(metrics['public_pending']),'|'),('| Private (count only) | {} |'.format(metrics['private_count_only']),'|'),('| Not yet proven | {} |'.format(metrics['not_yet_proven']),'|'),('',''),('Private repository identities: NOT DISCLOSED','')]
    return '\n'.join(a+b for a,b in rows)+'\n'
