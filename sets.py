numbers={100,74,56,23}
print(numbers)
print(numbers)
print(type(numbers))

print(74 in numbers)

#adding a single item
numbers.add("mexico")
print(numbers)

#adding multible item 
numbers.update([500,600,700])
print(numbers)


#removing set items
numbers.remove(100)
print(numbers)

numbers.discard(1)
print(numbers)

numbers.clear()
print(numbers)