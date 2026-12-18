"""Check the rematching identity in §3 for all column-matchable pairs to size nine."""
from pathlib import Path
exec(Path(__file__).with_name("lr.py").read_text().split("cnt = Counter()")[0])
def boxes(t,u):
    return sorted(((j,i) for i,row in enumerate(t,1) for j in range((u[i-1] if len(u)>=i else 0)+1,row+1)),reverse=True)
num=fail=0
for n in range(2,10):
 for a in range(1,n):
    data={t:[(u,boxes(t,u)) for u in parts(a) if len(t)>=len(u) and min(sub(t,u))>=0]for t in parts(n)}
    for t in parts(n):
        for s in parts(n):
            if not ge(s,t):continue
            for u,B in data[t]:
                for U,C in data[s]:
                    if any(J<j for (J,I),(j,i) in zip(C,B)):continue
                    if any(I>i for (J,I),(j,i) in zip(C,B) if J==1):
                        if fail==0:print('Unrepaired example',t,u,s,U,B,C)
                        fail+=1
                    k=sum(J==1 for J,I in C)
                    z=sum(j==1 for j,i in B)
                    b=n-a
                    P=B[:b-z]+B[b-z+k:]+B[b-z:b-z+k]
                    slack=0
                    for d,((J,I),(j,i)) in enumerate(zip(C,P)):
                        assert J>=j and (J>=2 or I<=i)
                        v=n-d-J+3*i-1-2*I+3*(J-j)
                        assert v>=0
                        slack+=v
                    assert slack==3*(A(t)-A(u))-2*(A(s)-A(U))
                    num+=1
print(num,fail)
