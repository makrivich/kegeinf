a='0123456789abcdefghijk'
for x in a:
    v=int(f'82934{x}2',21)+int(f'2924{x}{x}7',21)+int(f'67564{x}8',21)
    if v%20==0:
        print(v//20)
        break