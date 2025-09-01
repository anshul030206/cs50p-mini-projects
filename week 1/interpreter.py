m=input("Expression: ")
m=m.strip()
parts=m.split(" ")
x=float(parts[0])
y=parts[1]
z=float(parts[2])
match y:
    case "+":
        print(f"{x+z:.1f}")
    case "-":
        print(f"{x-z:.1f}")
    case "*":
        print(f"{x*z:.1f}")
    case "/":
        print(f"{x/z:.1f}")
    case _:
        print("error")