def test(items):
    newitem = []
    newitem.append(items[0])
    for i in items:
        count = 0
        for j in newitem:
            if i == j:
                count += 1
        if count == 0:
            newitem.append(i)

    print newitem
