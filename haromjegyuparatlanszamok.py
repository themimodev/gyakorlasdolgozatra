i = 111
while i <= 999:
    print(i, end=" ")
    i += 2
print()

print("Háromjegyű páratlan számok [111; 999]")
elso=111
db=445
i=0
while i<db:
    eloallitottSzam=i*2+elso
    print(eloallitottSzam, end=" ")
    i = i + 1
    if i % 30 == 0:
        print()
print("\n")