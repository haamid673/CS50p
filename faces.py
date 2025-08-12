str1=input()

if ":)" in str1:
    str1=str1.replace(":)", "🙂")
if ":(" in str1:
    str1=str1.replace(":(", "🙁")
print(str1)
