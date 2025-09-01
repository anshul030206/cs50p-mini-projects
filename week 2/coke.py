d=int(50)
while d>0:
    print("Amount Due:",d)
    coin=int(input("Insert Coin: "))
    if coin not in (25,10,5):
        d=d
    else:
        d=d-coin
print("Change Owed:",d*-1)