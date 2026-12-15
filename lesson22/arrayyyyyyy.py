import array as arr
a1= arr.array('i', [1,2,3,4,5,6,7,8,9,10])
print(a1)
for i in range(0,10):
    print(a1[i])
a1.insert(10,27)
print(a1)
a1.append(999)
print(a1)
'''Write a program to create an array with the following elements - [1, 3, 5, 3, 7, 9, 3]. Then find the number of occurrences of number 3 in the array. Also, print the reversed array.'''
a2=arr.array('i', [1,3,5,3,7,9,3])
count= 0
for i in range(0,7):
    if a2[i]==3:
        count= count+1
print(count)