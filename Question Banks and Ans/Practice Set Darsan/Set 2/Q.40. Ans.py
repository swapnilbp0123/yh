# Python program to split a list based on first character of word.
words = ['apple', 'banana', 'apricot', 'cherry', 'blueberry', 'avocado','blackberry', 'cranberry', 'cantaloupe', 'date', 'dragonfruit','elderberry', 'fig', 'grape', 'guava', 'honeydew', 'kiwi', 'lemon','lime', 'mango', 'nectarine', 'orange', 'papaya', 'peach', 'pear','pineapple', 'plum', 'pomegranate', 'quince', 'raspberry', 'strawberry','tangerine', 'watermelon']
od = {}
for i in words:
    if i[0] not in od:
        od[i[0]] = [i]
    else:
        od[i[0]].append(i)
for i in od:
    print(f"{i} --> {od[i]}")

# -----------------------------------------------------------------------------------------

words = ['apple', 'banana', 'apricot', 'cherry', 'blueberry', 'avocado','blackberry', 'cranberry', 'cantaloupe', 'date', 'dragonfruit','elderberry', 'fig', 'grape', 'guava', 'honeydew', 'kiwi', 'lemon','lime', 'mango', 'nectarine', 'orange', 'papaya', 'peach', 'pear','pineapple', 'plum', 'pomegranate', 'quince', 'raspberry', 'strawberry','tangerine', 'watermelon']
words.sort()
sorted = []
temp = []
current = words[0]
for i in range(0, len(words)):
    if words[i][0] == current[0]:
        temp.append(words[i])
    else:
        sorted.append(temp)
        current = words[i]
        temp = []
        temp.append(words[i])
print(sorted)