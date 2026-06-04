#Strings
name = "Niraj"
print("Hello, " + name)
print(name + ", Bhatt")
print('he said, "i want eat food"')
print("he said, \"i want eat food\"")

#multiline string using triple quotes
apple='''he said, 
hey niraj
are u good
"i want eat food"'''
print(apple)

#string indexing and slicing
print(name[0]) #N
print(name[1]) #i
print(name[0:3]) #Nir
print(name[-1]) #j
print(name[0:-1]) #Nira
print(name[:len(name)-1]) #Nira same as above means 0 to 4

print("lets use for for loop\n")
for i in name:
    print(i)
print(len(name))

#string methods
print("Hello, " , name)
print("Hello, " + name)

print(name.upper()) #NIRAJ
print(name.lower()) #niraj

a="!!! Niraj !!!!!"
print(a.rstrip("!")) # removes trailing exclamation marks
print(a.replace("Niraj", "Bhatt")) # replaces "Niraj" with "Bhatt"
print(a.upper())
print(a.split(" ")) # splits the string into a list of words
print(a.swapcase()) # swaps the case of each character

