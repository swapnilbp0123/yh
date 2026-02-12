# Python program to remove key values pairs from a list of dictionaries.
data = [{"name": "Alice", "age": 25, "city": "Delhi"},{"name": "Bob", "age": 30, "city": "Mumbai"},{"name": "Charlie", "age": 35, "city": "Chennai"}]
ktr = "age"
for i in data:
    i.pop(ktr)
print(data)