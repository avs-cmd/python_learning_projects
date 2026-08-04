d={'avni':90,"ayuu":9,"battery":87}
ask=input("enter the student's name: ")
if ask not in d:
    print("student not found")
else:
    print( ask ,"marks: " ,d[ask])