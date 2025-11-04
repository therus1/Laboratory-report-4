def Numerologist(name):
    name = name.lower()
    name = name.replace(" ", "")
    letters = []
    sum = 0
    for i in range(len(name)):
        letters += name[i]
    for i in range(len(letters)):
        sum += ord(letters[i]) - ord('a') + 1
    print(sum)


Numerologist('')
