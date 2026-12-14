def parse(iname):
    input=open(iname)
    ncheck= False
    scheck= False
    output=""
    subscripts = {0:'\u2080', 1: '\u2081', 2: '\u2082', 3: '\u2083', 4: '\u2084', 5: '\u2085', 6: '\u2086', 7: '\u2087', 8: '\u2088', 9: '\u2089' }
    for n in input:
      for i in n.split():
        if ncheck:
            ncheck=False
            if i=="-2":
                output+="\n"
                continue
            else: output+=", " 
        match i:
            case "0" | "1" | "2" |"3"|"4"|"5":
                if scheck:
                    output+=subscripts[int(i)]
                else: output+=i
                continue
        scheck=False
        match i:
            case "-1":
                output+="~"
            case "-2":
                ncheck=True
            case "-3":
                output+=":"
            case "-5":
                output+= ")+ "
            case "-4":
                output+= " = "
            case "-6":
                output+= ")* "
            case "-7":
                output+= ")- "
            case "-8":
                output+= ")/ "
            case "-9":
                output+= ")^ "
            case "-10":
                output+="."
            case "-11":
                output+="A"
                scheck=True
            case "-12":
                output+="??"
            case "-13":
                output+=" \u2192 "
            case _:
                output+= " ?"+i+"? "
    return output

if __name__=="__main__":
    pr=parse("input.txt")
    print(pr)

