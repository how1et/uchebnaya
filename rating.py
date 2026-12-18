def update_rating(name, score):
    players = {}

    f = open('rating.txt', 'a+', encoding='utf-8')
    f.seek(0)
    for line in f:
        if line.strip() == '':
            continue
        result = line.split('. ', 1)[1]
        nick, best = result.rsplit(' → ', 1)
        players[nick] = int(best)
        if nick.lower() == name.lower():
            name = nick
    f.close()

    if name not in players or score > players[name]:
        players[name] = score

    top = sorted(players, key=players.get, reverse=True)
    print('Личный рекорд:', players[name])
    print('\nТоп-10 игроков')

    f = open('rating.txt', 'w', encoding='utf-8')
    for i, nick in enumerate(top, 1):
        line = f'{i}. {nick} → {players[nick]}'
        f.write(line + '\n')
        if i <= 10:
            print(line)
    f.close()
