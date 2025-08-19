#File=open("output.txt", "w")  
#File.write("king")

#File=open("output.pdf","w")
#File.write("king")

#File=open("musa.docx", "w")
#content="Country,Town,Village"
#File.write(content.upper())

#File=open("musa.docx", "r")
#data=File.read()
#print(data)

Filename = input("Enter the file name: ")
try:
    File = open(Filename, "r")
    data = File.read()
    print(data)
except FileNotFoundError:
    print(f"Error: The file '{Filename}' does not exist.")
finally:
    File.close()