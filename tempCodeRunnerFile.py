str1=input()
str2=""
str3=""
if ":)" in str1:
    str2=str1.replace(":)", "🙂")
if ":(" in str1:
    str3=str2.replace(":(", "🙁")
print(str3)