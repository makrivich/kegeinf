a='0123456789abcdefghijklmnopqrs'
for x in a:
    v=int(f'463{x}7921',29)+int(f'8241{x}153',29)
    if v%28==0:
        print(v//28)
        break