name =["John", "Doe", "Smith","Alice"]
name.sort()
print(name)
# list is mutable as the values can be changed like this way

coordinaties = (4, 5) # tuple is immutable as the values cannot be changed like this way
# coordinaties[0]=10 # this will give an error as the values cannot be changed
print(coordinaties)

set1 = {1, 2, 3} # set is mutable but it does not allow duplicate values
set1.add(4)
print(set1)

dst = {"name": "John", "age": 30} # dictionary is mutable and it allows key-value pairs
dst["age"] = 31 # changing the value of age
print(dst)