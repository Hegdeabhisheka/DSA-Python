#n=20
#num=n
#result=[]
#for i in range (1,num+1):
#    if num%i==0:
#        result.append(i)
#print(result)

#another solution 
import math

n = 36
result = []

for i in range(1, int(math.sqrt(n)) + 1):
    if n % i == 0:
        result.append(i)
        
        if n // i != i:   # fix here
            result.append(n // i)

print(result)