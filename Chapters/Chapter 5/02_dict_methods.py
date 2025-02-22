marks={"Zain":30,"Jutt":20,"Ali":20}
print(marks,type(marks))
print(marks.items()) # Give list in tuple form
print(marks.keys()) # Keys and values
print(marks.values()) 
marks.update({"Zain":20,"Adnan":30}) # Dict muatable like list and original dict is changed
print(marks)
print(marks.get("Zain2")) # It gives none
print(marks["Zain"]) # It returns an error
print(len(marks))

