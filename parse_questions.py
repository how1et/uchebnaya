from bs4 import BeautifulSoup as bs

sait = bs(open('questions_page.html', 'r', encoding='utf-8'), 'lxml')

questions = open('вопросы.txt', 'w', encoding='utf-8')

for table in sait.find_all('table')[:-1]: # -1 уже техническая таблица со ссылками на другие
    rows = table.find_all('tr')
    items = rows[-1].find_all('td') # беру -1 индекс чтоб если вопрос повторялся, брать его последнее использование в программе
    difficulty = items[1].get_text().strip()
    question = items[3].get_text().strip()
    answers = items[4].get_text().strip().replace('\xa0', ' ')
    correct_answer = items[4].find_all('b')[0].get_text().strip().replace('\xa0', ' ')
    questions.write(f'{question} | {difficulty} | {answers} | {correct_answer} \n')

questions.close()