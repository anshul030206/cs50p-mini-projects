

def main():
    x = get_int()
    print(x)


def get_int():
    while True:
        try:
            f = input("Date: ")
            f = f.strip()
            d = f.split(",")
            dates = f.split("/")

            if len(dates) == 3:
                month = int(dates[0])
                day = int(dates[1])
                year = int(dates[2])
                if not (1 <= month <= 12 and 1 <= day <= 31): 
                    continue

                result = f"{year}-"
                result += f"{month:02d}-"
                result += f"{day:02d}"
                return result

            elif len(d) == 2:
                s = d[0].split(" ")
                if len(s) != 2:
                    continue
                month_name = s[0].strip()
                day = int(s[1])
                year = int(d[1].strip())

                m = getm(month_name)
                if m is None or not (1 <= day <= 31):
                    continue

                result = f"{year}-"
                result += f"{m:02d}-"
                result += f"{day:02d}"
                return result

        except (ValueError, IndexError):
            continue  


def getm(x):
    months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]
    for i in range(len(months)):
        if months[i] == x:
            return i + 1
    return None 


main()