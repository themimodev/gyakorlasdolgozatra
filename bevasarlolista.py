lista=["kenyér", "tej", "tojás", "sajt"]
lista.append("alma")
lista[1] = "kefír"

i=0
darab=len(lista)
while i<darab:
    print(f"{i+1}. {lista[i]}")
    i+=1

print(lista[len(lista)-1])



