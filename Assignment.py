file = open("Assignment.pdf", "w")
file.write("Hello Kenya, Welcome to Africa.")

file = open("Assignment.pdf", "r")
data = file.read()
print(data)

#Modify content
file = open("Assignment.pdf", "w")
content = "Hello Kenya, Welcome to Africa"
file.write(content.upper())

try:
    file = open("Assignment2.pdf", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("File Not Found")