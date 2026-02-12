# Python program to scramble the letters of string in a given list.
# Original list:
# ['Python', 'list', 'exercises', 'practice', 'solution']
# After scrambling the letters of the strings of the said list:
# ['tnPhyo', 'tlis', 'ecrsseiex', 'ccpitear', 'noiltuos']

import random
given = ['Python', 'list', 'exercises', 'practice', 'solution']
scrambled =  []

for i in given:
    word = str(i)
    words = (list(word))
    random.shuffle(words)
    scr_word = "".join(words)
    scrambled.append(scr_word)
    words = []
print (scrambled)