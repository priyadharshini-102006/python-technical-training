set1={1,2,3,4,3,2}
print("after removing duplivcate")
print(set1)


print("unique word in element")
word="hii hello how"
set2=word.split()
list1=[]
for i in set2:
    if i not in list1:
        list.append(i)
i=len(list1)
print(i)


print("common element in two set")
set3={1,2,3,2}
set4={3,4,5,1}
com=set4 & set3
print(com)

print("vowels present in string")
sents="how are you"
var=('a','e','i','o','u')
for i in sents:
    if i in var:
        print(i)

print("characters in string are unique")
sents="world"
list2=set()
flag=0
for i in sents:
    if i in list2:
        flag=1
        break
    else:
        list2.add(i)
if flag==1:
    print("char is not unique")
else:
    print("char is unique")

print("missing num in set  from 1 to n")
n=9
set6={1,3,4,5,8}
set7=set(range(1,n+1))
diff=set7-set6
print(diff)

print("first repeated  element in set")
list3=[1,2,4,5,6,5]
set8=set()
for i in list3:
    if i in set8:
        print(i)
        break
    else:
        set.add(i)

print("string is pangram")
str="wertyjklkmnbvcx"
set9=set()
for i in str:
    if i !=" ":
        set9.add(i)
        break
if len(set9)==26:
    print("string in pangram")
else:
    print("string is not pangram")


