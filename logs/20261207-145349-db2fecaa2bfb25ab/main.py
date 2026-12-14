dict1=eval(input())
dict2=eval(input())
merged_dict=dict1.copy()
for k,v in dict2.items():
  merged_dict[k]=merged_dict.get(k,0)+v
print(dict(sorted(merged_dict.items())))