it = 4
ab = 10

while it>1:
    if it != 3:
        print(it)
    it = it-1

print("While loop execution is done")

while ab>1:
    if ab == 9:
        ab = ab-1
        continue
    if ab == 3:
        break
    print(ab)
    ab = ab-1

print("While loop execution is done")
