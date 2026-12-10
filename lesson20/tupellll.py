'''Outline:
Write a program to perform the following operations: 1. Create a tuple with different datatypes 2. Create another tuple of integers 3. Create a new tuple by adding 9 to the previous tuple 4. Count the occurrences of an element in the tuple 5. Perform slicing on the tuple'''
information=("ayushman",11,"grade six", "aLphabet internationaL schooL")
marks= (100,90,80,87,100)
newuple= marks+(9,)
print(newuple)
print(marks.count(100))
tupleA= (32,54,85,4,72,752,742,64)
print(tupleA[1:3+1])
print(tupleA[2:5+1])
print(tupleA[0:6+1])
print(tupleA[0:4+1:2])
print(tupleA[::-1])
if tupleA==tupleA[::-1]:
    print("pallindrom")
else:
    print("not")
