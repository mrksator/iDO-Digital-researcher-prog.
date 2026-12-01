with open("example.txt", "a") as file:
    content_new = file.write("Six\n")
    content_new = file.write("Seven\n")
    print(content_new)
    
file = open("example.txt", "r")
content = file.read()
print(content)
file.close()

num1 = "10"
num2 = "20"
print(num1 + num2)

age = 25
print("Мне ", age, "лет.")