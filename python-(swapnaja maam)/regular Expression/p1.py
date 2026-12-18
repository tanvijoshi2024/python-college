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


import re
text="My contact no is 23534745"
result=re.findall(r'\d+',text) #d for seperate each number
print(result)

#meta characters and their usage
text="Python is powerful"
print(re.findall("Python",text))
print(re.findall("power",text))# id p is capital nothing will print\

#Understanding repetition operators
text="a aa aaa b ab abb"
print(re.findall(r'a*',text))
print(re.findall(r'a+',text))
print(re.findall(r'a?',text))

#character class
text="PyThon123 Java456 C++"
print(re.findall(r'[A-Z]',text))
print(re.findall(r'[0-9]',text))
print(re.findall(r'[A-Za-z]+',text))

#grouping and alteration
text="I like python and java"
#pattern1=r"Java|Python"
pattern=r"Python|Java|"
print(re.findall(pattern,text))

#grouping example
text="2025-12-16"
pattern1=r"(\d{4})-(\d{2})-(\d{2})"
result=re.search(pattern1,text)
if result:
    print(result.group(0))
    print(result.group(1))
    print(result.group(2))
    print(result.group(3))
    
#COMMON PATTERNS AND TECHNIQUES
#1.Word boundaries
text="cat category scatter cat"
print(re.findall(r'\bcat\b',text))

#2.greedy and non greedy matching
text="<p>Hello</p><p>World<p>"
print(re.findall(r'<.*>',text))
print(re.findall(r'<.*?>',text))

#3. case-insensitive matching
text="Python PYTHON python"
print(re.findall(r'python',text,re.IGNORECASE))

#
text="Python is easy .python is powerful"
#search
print(re.search(r'Python',text))
#find all
print(re.findall(r'Python',text))
#replace
print(re.sub(r'Python','Java',text))
#split
print(re.split(r'\s+',text))



