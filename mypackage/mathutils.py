def perimeter(length,breadth):
    return 2 * (length+breadth)

def cir(r):
    return 3.14*(r**2)

def unique(ls1):
    unq = list(set(ls1))        #removes duplicates
    return unq

if __name__ == "__main__":
    print("Testing ",perimeter(4,6),cir(4))


          