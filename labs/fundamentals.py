"""Run with --ask for interactive input, otherwise use repeatable examples."""
from datetime import date
from geometry import utils
from geometry.solid import cylinder
from random import Random
from time import perf_counter
import dis,sys

x = 'global'
def scope():
    x = 'local'
    print(x)  # local precedes enclosing, global and built-in scopes

def eligible(age):
    return 18 <= age <= 65 and age != 30

def nested(a,b,c):
    if a>=b:
        if a>=c: return a
        return c
    if b>=c:return b
    return c

def logical(a,b,c):
    return a if a>=b and a>=c else b if b>=c else c

def factorial(n):
    if n<0: raise ValueError('Nonnegative integers only')
    a=b=1
    for i in range(2,n+1):a*=i
    while n>1:
        b*=n
        n-=1
    return a,b

def mean(values):
    return sum(values)/len(values) if values else None

def fib(n,depth=0):
    print('  '*depth,'fib',n)
    return n if n<2 else fib(n-1,depth+1)+fib(n-2,depth+1)

def add(items):items.append(7)

def search(values,x):
    for i,value in enumerate(values):
        if x==value:return i
    return -1

def bubble(values):
    swaps=checks=0
    for stop in range(len(values)-1,0,-1):
        for j in range(stop):
            checks+=1
            if values[j]>values[j+1]:
                swaps+=1
                values[j],values[j+1]=values[j+1],values[j]
    return swaps,checks

def root(url):
    labels=url.split('/')[2].replace('www.','').split('.')
    return labels[-3] if labels[-2:]==['co','uk'] else labels[-2]

if __name__=='__main__':
    ask='--ask' in sys.argv
    def read(label,default):return input(label+' ') if ask else default
    name=read('Name','Pilot')
    age=int(read('Age','24'))
    print(f"{read('Greeting','Welcome')}, {name}. Birth year if birthday has passed: {date.today().year-age}")
    dis.dis(eligible)
    print(.1+.2,cylinder(2.,5.),eligible(age))
    a,b=float(read('First',3)),float(read('Second',5))
    print(a+b,a*b,sep=' / ')
    print(f"${float(read('Amount','15.779')):.2f}")
    for trio in [(3,6,1),(2,2,1),(-1,0,-5)]:
        assert nested(*trio)==logical(*trio)==max(trio)
    evens=[]
    for i in range(1,51):
        if not i%2:evens.append(i)
    i=2
    while i<=50:
        print(i,end=' ')
        i+=2
    print(evens,factorial(int(read('Factorial',5))))
    print(utils.area(3,4),utils.perimeter(3,4))
    scope()
    print(x,mean([]),fib(4),list(filter(lambda n:n%2,[1,2,3])))
    a=[1,2]; b=a; b[0]=99; print(a,b)
    b=a.copy(); b[0]=3; add(a); print(a,b)
    for n in ('5','1000'):print(n,int(n) is int(n))
    grades={7:[75,85]}; grades[7].append(95); print(mean(grades[7]))
    required={'Git','Python'}; completed={'Git','CAD'}
    print(required-completed,required|completed)
    queue=[];queue.append(1);queue.append(2);print(queue.pop(0),queue.pop())
    values=list(range(1000000))
    for k in (0,999999):
        start=perf_counter();i=search(values,k);print(i,perf_counter()-start)
    rng=Random(42);numbers=[rng.randrange(1000) for _ in range(100)]
    print(bubble(numbers));assert numbers==sorted(numbers)
    words=[str(rng.randrange(100000)) for _ in range(10000)]
    words.sort();print(words[:4]);words.sort(key=len);print(words[:4])
    word=read('Word','Level').lower()
    print(sum(c in 'aeiou' for c in word),word==word[::-1],root('https://www.google.co.uk/search'))
