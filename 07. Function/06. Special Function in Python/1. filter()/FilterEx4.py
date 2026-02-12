#Program for accepting List of words and filter only Palindrome words
#FilterEx4.py
print("Enter list of Words separated by comma:")
words=[word for word in input().split(",")]
print("List of Words=",words)
#['Python', 'liril', 'java', 'madam', 'level', 'hyderabad', 'mom']
palwords=list(filter(lambda word:word==word[::-1], words))
print("List of Palindrome Words=",palwords)