def dedos_abertos(pontos):

    dedos = []

    if pontos[4].x > pontos[3].x:
        dedos.append(1)
    else:
        dedos.append(0)

    if pontos[8].y < pontos[6].y:
        dedos.append(1)
    else:
        dedos.append(0)

    if pontos[12].y < pontos[10].y:
        dedos.append(1)
    else:
        dedos.append(0)

    if pontos[16].y < pontos[14].y:
        dedos.append(1)
    else:
        dedos.append(0)

    if pontos[20].y < pontos[18].y:
        dedos.append(1)
    else:
        dedos.append(0)

    return dedos


def identificar_letra(dedos):

    if dedos == [0,0,0,0,0]:
        return "A"

    if dedos == [0,1,1,1,1]:
        return "B"

    if dedos == [1,1,0,0,0]:
        return "L"

    if dedos == [0,1,1,0,0]:
        return "V"

    if dedos == [0,1,1,1,0]:
        return "W"

    if dedos == [1,0,0,0,1]:
        return "Y"

    return ""