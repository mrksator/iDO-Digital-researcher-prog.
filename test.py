s = "hello"
y = "abcdefg"
n = len(s + y)
print(n)

num = {1, 2, 3, 4, 5}
info = ("markusator", "TSU", 25)
if "markusator" in info:
    print(info)
else:
    print("Недействительно")
j = max(num)
print(j)

lang = {"Python": "Гвидо Р.",
        "C#": "Андерс Х.",
        "Java": "Джеймс Г.",
        "C++": "Бьёрн С."}
print("Создателем языка Java является", lang["Java"])