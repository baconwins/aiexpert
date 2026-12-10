'''First, create a dictionary that consists of - id, name, class and subject integration of students. Then, write a program to retrieve unique entries and eliminate the rest.'''
mydict= {'Name':'Ayushman', 'ID':'AIS5504', 'Class':'6th grade', 'subjects': ['math','english','sst', 'biology','chemistry','physics','hindi','games','tamil'] }
print(mydict)
#accesing particular key value
print(mydict['subjects'])
mydict['acheivement']= '7'
print(mydict['acheivement'])
print(mydict)
mydict['Class']= 'grade 7'
print(mydict)
mydict.pop('ID')
print(mydict)
mydict['subjects'][6]= 'French'
print(mydict)
mydict['subjects'].append('Hindi')
print(mydict)
print(mydict.items())
for key,value in mydict.items():
    print(value)
print(len(mydict))
print(mydict.values())