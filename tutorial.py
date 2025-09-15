# Declare variables simply with the = sign
a = "some text"     # string
b = 1               # "int"
c = 3.141           # float
d = b + c           
print(a,b,c,d)

# There are also some "collection" data types

my_list = [c,d]                 # List of one datatype (e.g. floats)
first_element = my_list[0]
print(my_list,first_element)
my_tuple = (a,b,c)              # Tuple with mixed datatypes
second_element = my_tuple[1]
print(my_tuple,second_element)
my_dict = {"key":"value",b:c}   # dictionary which maps keys to values
my_value = my_dict.get("key","default")     # retrieve the value of key "key"
default_value = my_dict.get("no_key","default") # Try to retrieve the value of key "no_key", results "default"
print(my_dict,my_value,default_value)
