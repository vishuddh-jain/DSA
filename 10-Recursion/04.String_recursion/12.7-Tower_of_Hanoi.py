def tower_of_hanoi(n,source,destination,auxilliary):
    if n == 0:
        return
    if n == 1:
        print(source,'-->',destination)
        return
    
    tower_of_hanoi(n-1,source,auxilliary,destination)
    print(source,'-->',destination)
    tower_of_hanoi(n-1,auxilliary,destination,source)

n = 3
tower_of_hanoi(n,'source','destination','auxilliary')