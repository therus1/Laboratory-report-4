def acronyms2():
    words = str(input("Enter your words to be converted: "))
    wordlist = words.split(" ")
    letters = [i[0].upper() for i in wordlist]
    result = "".join(letters)
    return result


print(acronyms2())
