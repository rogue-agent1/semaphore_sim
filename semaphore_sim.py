#!/usr/bin/env python3
"""Dining philosophers with semaphores."""
import sys, random
class Semaphore:
    def __init__(self,val=1): self.val=val; self.queue=[]
    def wait(self,pid):
        if self.val>0: self.val-=1; return True
        self.queue.append(pid); return False
    def signal(self):
        if self.queue: return self.queue.pop(0)
        self.val+=1; return None
n=int(sys.argv[1]) if len(sys.argv)>1 else 5
forks=[Semaphore(1) for _ in range(n)]
random.seed(42)
print(f"Dining Philosophers ({n}):\n")
for round in range(5):
    order=list(range(n)); random.shuffle(order)
    eating=[]
    for p in order:
        left,right=p,(p+1)%n
        # Resource ordering to prevent deadlock
        first,second=min(left,right),max(left,right)
        if forks[first].wait(p) and forks[second].wait(p):
            eating.append(p)
        else:
            forks[first].signal(); forks[second].signal()
    print(f"  Round {round}: eating={eating}, waiting={[p for p in range(n) if p not in eating]}")
    for p in eating:
        forks[p].signal(); forks[(p+1)%n].signal()
