a='0123456789abcdefgh'
for x in a:
    v=int(f'11h{x}05',18)+int(f'3f{x}54{x}8',18)+int(f'g{x}{x}{x}9',18)
    if v%14==0:
        print(v//14)
        break