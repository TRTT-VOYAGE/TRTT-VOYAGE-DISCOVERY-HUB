def chunk_repository_batch(value):
 if not isinstance(value,dict): raise ValueError('input must be object')
 rows=value.get('items'); size=value.get('chunk_size')
 if not isinstance(rows,list) or isinstance(size,bool) or not isinstance(size,int) or size<1 or size>100: raise ValueError('items and chunk size 1..100 required')
 return [rows[i:i+size] for i in range(0,len(rows),size)]
