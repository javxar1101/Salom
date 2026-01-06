import os
os.system("cls")
l1=[]
set1={100, 20, 45, 80, 70, 50}
set2={30, 55, 70, 60, 20, 100}
set1.update(set2)
for i in set1:
    if i>60:
        l1.append(i)
print(sum(l1)/len(l1)) 