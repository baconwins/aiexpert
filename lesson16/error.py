try:
    num1= int(input("Enter a number"))
    num2= int(input("Enter another number"))
    ans= num1//num2     
    print(ans)
except:
    print("error occured")
finally:
    print("i will run no matter what")