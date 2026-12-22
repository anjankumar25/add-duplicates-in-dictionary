a={
    "anjan":67,
    "ban":89,
    "ksud":98,

}
b={
    "asj":98,
    "gsd":90,
    "gf":26,
    "anjan":67,
}
C={}
c=0
for i,j in a.items():
      C[i]=j
        

for k,l in b.items():
     if k in C:
           C[k]=C[k]+l
     else:
           C[k]=l
               

print(C)

            