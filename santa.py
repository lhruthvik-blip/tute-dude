import random

f= open("santaname.txt", "r")
content = f.read()
l=[]
for line in content.splitlines():
    l.append(line)
f.close()
l=list(dict.fromkeys(l))
print(l)
dcount={}
d={}
for name in l:
    dcount[name] = dcount.get(name, 0) + 1
print(dcount)

rl=random.shuffle(l)

for name in l:
    d[name]=name
print(d)
