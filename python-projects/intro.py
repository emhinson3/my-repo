print("Hello World!")

# Single line comment
'''
    block of comments
    multi line comments
'''

# comment out blocks of text with cntl+/
x=10
y=1.5
z=2
x="hello"

# floor division (rounds down)
x=100//10
print(x)
y=1.5
x=int(y) #casts data type
print(x)

min_value = min(1,3)
min_value = min([4,3,5,6])
r = 2**4  #2^4
r = pow(2,4)  #2^4
print(r)

# if statements
if x>10:
    x=5
    y=100

if x>10 and y<5:
    x=0
    y=100

if x>10 or y>20:
    x=0
    y=100

if x>10:
    print(10)
elif y>10:
    print("y")
else:
    print("neither")


# for loops
'''
    for(int i=0; i<5; i++){
        ....
    }
'''
for i in range(5):
    print(i)

# process a list/array (good for starting anywhere in the list)
lst=[1,2,3,4,5]
for i in range(len(lst)-1,-1,-1):
    print(i, lst[i])

# gives you entire list with index i and value val (good for simple start at the beginning of list)
print("BREAK")
for i, val in enumerate(lst):
    print(i,val)

# for each loop (starts at beginning and goes to end (need range to have a range))
for value in lst:
    print(value)


# while loops
count=0
while count<10:
    print(count)
    count+=1  #python doesn't have i++, so need to do += instead



# 1st: modulus, 2nd: modulus, 3rd: if statement

for i in range(1,21):
    if i%3==0:
        print(i)

count=1
sum_even=0
while count<=50:
    if count%2==0:
        sum_even+=count
    count+=1
print(sum_even)

numbers=[5,8,2,15,10,3,7]
for num in numbers:
    if num>5:
        print(num,end=" ")
print()




# FUNCTIONS
def hello():
    print("Hello World!")
hello()

# give default parameter
def greeting(name="buddy"):
    print("Hello",name)
greeting("Bob")
greeting()

# PRACTICE FUNCS
def swap(lst):
    tmp=lst[0]
    lst[0]=lst[len(lst)-1]
    lst[len(lst)-1]=tmp

lst=[0,3,8,4,5]
lst2=[7,4,9,1,6]
swap(lst)
print(lst)
swap(lst2)
print(lst2)



# STRINGS
demo="Bob's email address is"
email="bob@gmail.com"
my_string=demo+" "+email
print(my_string)

for c in demo:
    print(c)
last_char=email[-1]
print(last_char)

if "gmail" in email:
    print("has a gmail address")
#string slicing
domain=email[4:]
print(domain)