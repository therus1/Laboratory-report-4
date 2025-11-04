def caecar_cipher():

    setting = input('Would You like to Encode or Decode? ')
    if setting.lower() == "encode":
        str = input("Enter your string: ")
        key = int(input("Enter your key: "))
        letters = []
        new_letters = []
        new_string = ""
        for i in range(len(str)):
            letters += str[i]

        for i in range(len(letters)):
            new_letters += chr(ord(letters[i])+key)

        for i in range(len(new_letters)):
            new_string += new_letters[i]

        print(f"Your encoded string is: '{new_string}'")

    if setting.lower() == "decode":
        str = input("Enter your string: ")
        key = int(input("Enter your key: "))
        letters = []
        new_letters = []
        new_string = ""
        for i in range(len(str)):
            letters += str[i]

        for i in range(len(letters)):
            new_letters += chr(ord(letters[i])-key)

        for i in range(len(new_letters)):
            new_string += new_letters[i]

        print(f"Your decoded string is: {new_string}")


caecar_cipher()
