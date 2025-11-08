file = open("NewFile.txt","w")
file.write("Hello World!\n")
file.close()

file = open("NewFile.txt","r")
content = file.read()
print(content)
file.close()

with open("NewerFile.txt","a") as file:
    file.write("HELLO WORLD!\n")