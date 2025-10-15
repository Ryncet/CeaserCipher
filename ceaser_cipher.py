running = True
letters = "abcdefghijklmnopqrstuvwxyz"
letters += letters.upper()

while running:
    print("1: Shuffle Code")
    print("2: Decode it ")
    print("3: Quit Program")
    answer = input("Enter a Number: ")
    if answer == "1":
        code = input("Enter a code: ")
        shift = int(input("Enter the Amount You Wanted to be Shifted: "))
        finalprod = ""
        for i in code:
            if i in letters:
                index = (letters.index(i) + shift) % len(letters)
                finalprod += letters[index]
            else:
                finalprod += i
        print("Code has been Shifted")
        print(finalprod)
    elif answer == "2":
        code = input("Enter a code: ")
        shift = int(input("Enter the Key: "))
        finalprod = ""
        reversedshift = -1 * shift
        for i in code:
            if i in letters:
                index = (letters.index(i) + reversedshift) % len(letters)
                finalprod += letters[index]
            else:
                finalprod += i
        print("Code has been Reveresed")
        print(finalprod)
    elif answer == "3":
        print("Thank You For Your Service")
        running = False
    else:
        print("You Entered A Invalid Combo")
