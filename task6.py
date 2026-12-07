s = input()
result = ""

for i in s:
    if not i.isdigit():
        result += i

print(result)