def build_proof_metrics(*,public_registered,public_connected,private_attested,expected_total=104):
    values=(public_registered,public_connected,private_attested,expected_total)
    if any(isinstance(v,bool) or not isinstance(v,int) or v<0 for v in values): raise ValueError('counts must be non-negative integers')
    if public_connected>public_registered: raise ValueError('connected public count cannot exceed registered count')
    total=public_registered+private_attested
    return {'total':total,'expected_total':expected_total,'reconciled':total==expected_total,'public_registered':public_registered,'public_connected':public_connected,'public_pending':public_registered-public_connected,'private_count_only':private_attested,'private_identity_disclosed':False,'not_yet_proven':(public_registered-public_connected)+private_attested}
