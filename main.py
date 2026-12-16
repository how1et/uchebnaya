import random
import re
import time

from rating import update_rating

class Player:
    def __init__(self, name):
        self.name = name
        self.level = 0

class Game:
    def __init__(self, difficulty):
        self.difficulty = difficulty
        self.used = []

    def get_question(self):
        data = open('вопросы.txt', 'r', encoding='utf-8').readlines()
        possible = [x for x in data if re.search(rf'(\({str(self.difficulty)} уровень\))', x.split(' | ')[1])]
        result = random.choice(possible)
        self.used.append(result)
        return result

    def move(self, player):
        qst = self.get_question()
        question, difficulty, answers, correct_answer = qst.split(' | ')

        print(f'\nВопрос {self.difficulty} из 14')
        print(question)
        for x in ['B:', 'C:', 'D:', 'В:', 'С:']:
            answers = answers.replace(x, '\n' + x)

        print(answers)

        answer = ''
        while answer not in ['A', 'B', 'C', 'D']:
            answer = input('Введи A, B, C или D: ').upper()
            answer = answer.replace('А', 'A').replace('В', 'B').replace('С', 'C').replace('Д', 'D')

        if answer == correct_answer[0]:
            player.level += 1
            print('Правильно!')
            time.sleep(1)
        else:
            print('Неправильно. Правильный ответ:', correct_answer)
            time.sleep(1)

        self.difficulty += 1


name = input('Введи никнейм: ')
while name == '':
    name = input('Никнейм не может быть пустым. Введи ещё раз: ')

player = Player(name)
game = Game(1)

while game.difficulty <= 14:
    game.move(player)

print(f'\nТвой результат: {player.level} из 14')
update_rating(player.name, player.level)
