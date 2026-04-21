a=[10,20,30,40,50]
a.append(50)
a.append(5)
a.append(6)
a.append(7)
print(a)

a.remove(50)
print(a)
if 99 in a:
    a.remove(99)

a.pop()
print(a)
a.pop(2)
print(a)

a.sort()
print(a)
a.reverse()
print(a)

slice=a[2:4] #up to but not including index 4 (so 2 elements)
print(a,slice)

b=a #pointing to same memory address so if you change one, the other changes too
print(a,b)
b[0]=99
print(b,a)

b=a.copy() #now not changing the same
b=a[:] #or this way also makes a copy
print(b[-2])

empty=[]
empty.append(5)
for val in a:  # for each loop (for each val in a)
    if val<=100 and val>=20:
        empty.append(val)
print(empty)

empty=[0]*5
print(empty)
empty[0]=50

squares=[]
for val in range(1,10):
    squares.append(val*val)
print(squares)
# LIST COMPREHENSION (equivalent to prev for loop)
squares=[x*x for x in range(1,10)]
print(squares)

aset=set() #set does not allow duplicates, unordered (order not guaranteed)
aset.add(1)
aset.add(1)
aset.add(2)
aset.add(3)
aset.add(3)
print(aset)
no_dups=set([1,1,1,2,2,2,33,3,3,3]) #get rid of duplicates
print(no_dups)

fav_foods={'kathleen':'tacos','steve':'pizza','savannah':'fries','michelle':'pasta','patrick':'ribs'}
print(fav_foods)

if 'dan' in fav_foods:
    food=fav_foods['dan']
else:
    fav_foods['dan']='brownies'
    food=fav_foods['dan']

food=fav_foods.get('bob','pie') #give default with pie (can do without and will give you None)
print(food)

#iterate through dictionary (key is name, value is food)
for key,value in fav_foods.items():
    print(key,value)

for key in fav_foods:
    print(key)