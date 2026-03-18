#1
ll= [1, 2, 3, 4, 5, 6]
def filtra_dispari(ll):
    l= []
    for elem in ll:
        if elem % 2 == 0:
            pass
        else:
            l.append(elem)
    print(l)
ll= [1, 2, 3, 4, 5, 6]
filtra_dispari(ll)
#2
ll= [1, 2, 3, 4, 5, 6]
def somma_dispari(ll):
    l= 0
    for elem in ll:
        if elem % 2 == 0:
            pass
        else:
            l = l + elem
    print(l)
ll= [1, 2, 3, 4, 5, 6]
somma_dispari(ll)
#3
ll= [123, 456]
i= len(ll)
def spezza_lista(ll, i):
    l1= ll[0: i]
    l2= ll[i: 0]
    print(l1, l2)
spezza_lista(ll, i)
#4
strin= 'a b c d'
def conta_spazi(strin):
    num= 0
    for elem in strin:
        if elem == ' ':
            num += 1
        else:
            pass
    print(num)
string= 'a b c d e'
conta_spazi(string)
#5
#6
string= 'abc de'