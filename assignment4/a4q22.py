# Q22. Write a function to find the largest element in a list.

def big(a):
    m = a[0]
    for x in a:
        if x > m:
            m = x
    return m

print(big([3, 19, 7, 11]))
