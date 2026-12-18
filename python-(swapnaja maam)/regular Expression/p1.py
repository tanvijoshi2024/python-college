text="""
My name is diya.
my email is m@gmail.com.
contact is 58893289
my alternative no is 2423495353
"""
text="call me at 325246 or 7967845"
numbers=[]
for word in text.split():
    if word.isdigit():
        numbers.append(word)
print(numbers)