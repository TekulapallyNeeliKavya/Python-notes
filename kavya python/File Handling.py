f = open("data.txt","r")

#Writing data to a file.
#write()
f = open("data.txt","w")
f.write("Hello,Python!\n")
f.close()
#writelines()
f = open("data.txt","w")
f.writelines(["line 1 \n","Line 2\n","Line 3\n"])
f.close()

#Reading data from a file.
#read()
f = open("data.txt","r")
print(f.read())
print(f.read(5))
f.close()
#readline()
f = open("data.txt","r")
print(f.readline())
print(f.readline())
f.close()

#Random access file operation.
f = open("data.txt","r")
print(f.read(5))
print("Pointer at ",f.tell())
f.seek(0)
print(f.read(5))
f.close()
