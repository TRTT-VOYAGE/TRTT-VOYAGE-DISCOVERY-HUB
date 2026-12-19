def assert_deployment_not_authorized(value):
 if not isinstance(value,dict): raise ValueError('request must be object')
 if value.get('deployment_authorized') is True: return {'blocked':False,'reason':'separate explicit authorization supplied'}
 return {'blocked':True,'reason':'deployment is not authorized by Child PR creation','deployment_performed':False}
