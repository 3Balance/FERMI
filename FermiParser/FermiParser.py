dick = {
    -1: "~",
    -2: ",",
    -3: ":",
    -4: " = ",
    -5: " )+ ",
    -6: " )* ",
    -7: " )- ",
    -8: " )/ ",
    -9: " )^ ",
    -10: ".",
    -11: " A",
    -12: " ?? ",
    -13: " --> ",
    -14: " {",
    -15: "} ",
    -16: " SET",
}

subscripts = {
    0: "\u2080",
    1: "\u2081",
    2: "\u2082",
    3: "\u2083",
    4: "\u2084",
    5: "\u2085",
    6: "\u2086",
    7: "\u2087",
    8: "\u2088",
    9: "\u2089",
}


def clean_up_transmission(text: str) -> str:
    results = []
    for line in text.splitlines():
        if "----" in line:
            left = line.split("----", 1)[0].strip()
            results.append(str(int(left)))
        else:
            results.append(line)
    return "\n".join(results)


def parse_tokens(sequence_tokens: list) -> str:
    output = ""
    # first pass parse
    for i in sequence_tokens:
        if i >= 0:
            output += str(i)
            continue
        if i in dick:
            output += dick[i]
        else:
            output += f"?{i}?"

    # special case for double -2s
    output = output.replace(f"{dick[-2]}{dick[-2]}", "\n")

    return output


if __name__ == "__main__":
    sequence = ""
    with open("input.txt") as transmission_file:
        sequence = clean_up_transmission(transmission_file.read())
    tokens = [int(x) for x in sequence.split()]
    print(parse_tokens(tokens))
