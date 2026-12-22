def margeSortedArray(arr1,arr2,n,m):
    i = n - 1
    j = m - 1
    w = n + m - 1
    
    arr1 += [0] * len(arr2)
    # print(arr1)
    # print(arr2)
    # print(n,m,w)
    # print(i,j)
    # if 
    # print(arr2[j])
    while j >= 0:
        
        # print(arr1[i])
        if i >= 0 and arr1[i] > arr2[j]:
            print(arr1[i])
            arr1[w] = arr1[i]
            i -= 1
        else:
            arr1[w] = arr2[j]
            j -= 1
        w -= 1
    return arr1 
print(margeSortedArray([1,2,3],[3,4,5,6],3,4))
