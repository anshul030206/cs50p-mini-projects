x=input("File name: ")
x=x.strip().lower()
parts=x.split(".")
c=len(parts)
if c==2:
    e=parts[1]
    if e=="gif" or e=="jpeg" or e=="png":
        print("image/"+e)
    elif e=="jpg":
        print("image/jpeg")
    elif e=="pdf" or e=="zip":
        print("application/"+e)
    elif e=="txt":
        print("text/plain")
    else:
        print("application/octet-stream")
elif c==3:
    e=parts[2]
    if e=="gif" or e=="jpeg" or e=="png":
        print("image/"+e)
    elif e=="jpg":
        print("image/jpeg")
    elif e=="pdf" or e=="zip":
        print("application/"+e)
    elif e=="txt":
        print("text/plain")
    else:
        print("application/octet-stream")
else:
    print("application/octet-stream")