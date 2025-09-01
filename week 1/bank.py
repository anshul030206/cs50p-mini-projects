x=input("Greeting: ")
x=x.strip().lower()
parts=x.split(" ")
first=parts[0]
letter0=first[0]
c=len(first)
if c>=4:
    letter0=first[0]
    letter1=first[1]
    letter2=first[2]
    letter3=first[3]
    letter4=first[4]

    if first=="hello":
        print("$0")
    elif letter0=="h" and letter1=="e" and letter2=="l" and letter3=="l" and letter4=="o":
        print("$0")
    elif letter0=="h":
        print("$20")
    else:
        print("$100")
elif letter0=="h":
        print("$20")
else:
    print("$100")
