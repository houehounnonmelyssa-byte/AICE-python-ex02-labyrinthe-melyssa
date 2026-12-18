def solution(labyrinthe):
    ls=len(labyrinthe)
    cs=len(labyrinthe[0])

    départ=0
    arrivée=0
    for i in range(ls):
        for j in range(cs):
            if labyrinthe[i][j]=='S':
                départ=(i,j)
            elif labyrinthe[i][j]=='D':
                arrivée=(i,j)
    if  départ==0 or arrivée==0 :
        return None
    file=[départ]
    tete=0
    parent={départ:None}

    while tete<len(file):
        courant=file[tete]
        tete+=1

        if courant==arrivée:
            chemin=[]
            while courant is not None:
                chemin.append(courant)
                courant=parent[courant]
            chemin.reverse()    
            return chemin
        i,j=courant
        for coté in range(4):
            if coté==0:
                ni=i-1
                nj=j
            elif coté==1:
                ni=i+1
                nj=j
            elif coté==2:
                ni=i
                nj=j+1

            if ni<0 or ni>=ls or nj<0 or nj>=cs: continue
            if labyrinthe [ni][nj]==1: continue
            if(ni,nj) in parent: continue
            parent[(ni,nj)]=courant
            file.append((ni,nj))
    return None

print(solution([
['S', 0, 1, 0, 0],
[0, 0, 1, 0, 1],
[1, 0, 0, 0, 'D'],
]))                   



                  
