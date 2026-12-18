    """2.Write a program to find the second largest and second smallest elements in a
    list without using the sort() method. """
    l=[1,2,3,4,5,6]
    largest=l[0]
    smallest=l[0]
    for i in l:
        if i>largest:
            largest=i
        if i < smallest:
            smallest=i
    s_largest=l[0]
    s_smallest=largest
    for i in l:
        if i>s_largest and i!=largest:
            s_largest=i
        if i< s_smallest and i !=smallest:
            s_smallest=i
    print("Second largest:",s_largest)
    print("Second smallest:",s_smallest)


