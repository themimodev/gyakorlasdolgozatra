gyumolcs = ["alma", "körte", "szilva"]
gyumolcs[0] = "dinnye"
gyumolcs.append("dió")
print(gyumolcs[2])
print(len(gyumolcs))

i=0
darab=len(gyumolcs)
while i<darab:
    print(f"{i}: {gyumolcs[i]}")
    i+=1