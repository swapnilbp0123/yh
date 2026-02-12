#Program for accepting List of words and filter only Palindrome words
#FilterEx5.py
def pal(word):
    return  word==word[::-1]

#main program
print("Enter list of Words separated by comma:")
words=[word for word in input().split(",")]
print("List of Words=",words)
#['Python', 'liril', 'java', 'madam', 'level', 'hyderabad', 'mom']
palwords=list(filter(pal, words))
print("List of Palindrome Words=",palwords)
