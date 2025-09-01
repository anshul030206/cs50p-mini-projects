def main():
    x=input("What time is it? ")
    r=convert(x)
    if 7 <= r <= 8 :
        print("breakfast time")
    elif 12 <= r <= 13 :
        print("lunch time")
    elif 18 <= r <= 19 :
        print("dinner time")
    else :
        print("")

def convert(time):
    hm=time.split(":")
    h=float(hm[0])
    m=float(hm[1])
    m=m/60
    return h+m


if __name__ == "__main__":
    main()