liste = ["345","sadas","324a","14","kemal"]

for eleman in liste:
    
    try: 
        eleman = int(eleman) 
        print(eleman)
    except:
        pass
    
def çift_mi(sayı):
    
    if (sayı % 2 == 0):
        return sayı
    else:
        raise ValueError
liste = [34,2,1,3,33,100,61,1800]

for i in liste:
    try:
        print(çift_mi(i))
    except ValueError:
        pass