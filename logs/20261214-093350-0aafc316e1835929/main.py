d=eval(input())
k=int(input())
new_dictionary={key:value for key,value in dictionary.items() if value>k}
print(new_dictionary)