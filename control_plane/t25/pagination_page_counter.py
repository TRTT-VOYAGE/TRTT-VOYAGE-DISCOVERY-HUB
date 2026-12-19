def aggregate_pagination_pages(value):
 if not isinstance(value,list) or any(isinstance(x,bool) or not isinstance(x,int) or x<0 for x in value): raise ValueError('page counts must be non-negative integers')
 return {'pages':len(value),'items':sum(value),'empty_pages':sum(1 for x in value if x==0)}
