#code de base sans interface

def tri_selection(liste):
    etapes=[]
    for i in range(len(liste)-1):
        i_mini=i
        for j in range(i+1,len(liste)):
            if liste[j]<liste[i_mini]:
                i_mini=j
        temp=liste[i]
        liste[i_mini],liste[i]=liste[i],liste[i_mini]
        etapes.append(liste.copy())

        print("liste à l'étape", i+1, "=", liste)
        print("variable temporaire à l'étape 1 =", temp, "\n")

    return etapes

print(tri_selection([12,9,10,3,2,7,20,11]))