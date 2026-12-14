def parse(iname):
    input=open(iname)
    ncheck= False
    scheck= False
    output=""
    subscripts = {0:'\u2080', 1: '\u2081', 2: '\u2082', 3: '\u2083', 4: '\u2084', 5: '\u2085', 6: '\u2086', 7: '\u2087', 8: '\u2088', 9: '\u2089' }
    dick = {-1: "~", -3: ":", -4:" = ", -5:")+ ", -6: ")* ", -7: ")- ", -8: ")/ ", -9:")^ ", -10:".",-11:"A",-12:"??",-13:" \u2192 "}
    n=input.read()
    seq=[int(x) for x in n.split()]
    for i in seq:
        if ncheck:
            ncheck=False
            if i==-2:
                output+="\n"
                continue
            else: output+=", " 
        if i>=0:
            if scheck:
                output+=subscripts[i]
            else: output+=str(i)
            continue
        scheck=False
        if i==-2: 
            ncheck=True
            continue
        if i in dick: output+=dick[i]
        else: output+= " ?"+str(i)+"? "
        if i==-11: scheck==True
    return output

if __name__=="__main__":
    pr=parse("input.txt")
    print(pr)

