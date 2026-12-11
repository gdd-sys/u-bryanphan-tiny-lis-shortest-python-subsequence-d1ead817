import os
from bisect import bisect_left
name = os.listdir('/input')[0]
nums = list(map(int, open('/input/' + name).read().split()))
t, p = nums[0], 1
out = []
for _ in range(t):
    n = nums[p]
    p += 1
    tails = []
    for x in nums[p:p + n]:
        j = bisect_left(tails, x)
        if j == len(tails):
            tails.append(x)
        else:
            tails[j] = x
    p += n
    out.append(str(len(tails)))
open('/output/' + name, 'w').write('\n'.join(out))
