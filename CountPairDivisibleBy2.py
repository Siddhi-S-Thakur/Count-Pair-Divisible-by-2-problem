t = int(input())
while t > 0:
    n = int(input())
    l = list(map(int, input().split()))
    count = 0
    
    for i in range(0, len(l)-1):
        for j in range(i + 1, len(l)):
            if (l[i] + l[j]) % 2 == 0:
                count += 1
    print(count)
    t -= 1