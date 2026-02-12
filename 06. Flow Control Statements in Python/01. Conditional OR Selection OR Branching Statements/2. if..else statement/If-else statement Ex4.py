#program for accepting a word and decide whether It is Vowel OR Not
#IfElseStmtEx4.py
word=input("Enter Any Word:")
if "a" in word.lower() or "e" in word.lower() or "i" in word.lower() or "o" in word.lower() or "u" in word.lower():
    print("\t{} is VOWEL WORD".format(word))
else:
    print("\t{} is NOT VOWEL WORD".format(word))