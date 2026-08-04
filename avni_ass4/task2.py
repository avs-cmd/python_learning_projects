file=open(r"C:\samplee\output.txt","a+")
y=input("enter a line to write in a file: ")
file.write(y)
yy=input("enter a line to append in a file: ")
file.write(yy)
file.close()
print("success")


