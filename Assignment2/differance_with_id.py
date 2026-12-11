a = 10
b = 10
diff = id(a) - id(b)
print(id(a) == id(b))
print ("Value of diff:" , diff)
print ("value of id of a" , id(a))
print ("value of id of b" , id (b))


c = [10]
d = [10]

diff2 = id(c) - id(d)
print(id(c) == id(d))
print ("Value of diff2:" , diff2)
print ("value of id of c" , id(c))
print ("value of id of d" , id (d))
