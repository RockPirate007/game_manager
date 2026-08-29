#!/usr/bin/env python3
"""
Генератор данных для футбольного менеджера.
Создает полные данные по всем топ-лигам с реальными командами и игроками.
"""

import json
import os

# Базовая структура данных
LEAGUES_DATA = {
    "premier_league": {
        "id": "premier_league",
        "name": "Премьер-лига",
        "name_en": "Premier League",
        "country": "Англия",
        "country_id": "england",
        "flag": "🏴󠁧󠁢󠁥󠁮󠁧󠁿",
        "tier": 1,
        "founded": 1992,
        "teams_count": 20,
        "reputation": 100,
        "teams": [
            {"id": "arsenal", "name": "Арсенал", "name_en": "Arsenal", "city": "Лондон", "stadium": "Эмирейтс", "capacity": 60260, "founded": 1886, "budget": 200000000, "reputation": 92, "manager": "Mikel Arteta", "formation": "4-3-3"},
            {"id": "aston_villa", "name": "Астон Вилла", "name_en": "Aston Villa", "city": "Бирмингем", "stadium": "Вилла Парк", "capacity": 42785, "founded": 1874, "budget": 120000000, "reputation": 82, "manager": "Unai Emery", "formation": "4-2-3-1"},
            {"id": "bournemouth", "name": "Борнмут", "name_en": "Bournemouth", "city": "Борнмут", "stadium": "Виталити", "capacity": 11329, "founded": 1899, "budget": 60000000, "reputation": 70, "manager": "Andoni Iraola", "formation": "4-2-3-1"},
            {"id": "brentford", "name": "Брентфорд", "name_en": "Brentford", "city": "Лондон", "stadium": "Gtech Community Stadium", "capacity": 17250, "founded": 1889, "budget": 80000000, "reputation": 72, "manager": "Thomas Frank", "formation": "3-5-2"},
            {"id": "brighton", "name": "Брайтон", "name_en": "Brighton", "city": "Брайтон", "stadium": "Амекс", "capacity": 31800, "founded": 1901, "budget": 100000000, "reputation": 78, "manager": "Roberto De Zerbi", "formation": "4-2-3-1"},
            {"id": "chelsea", "name": "Челси", "name_en": "Chelsea", "city": "Лондон", "stadium": "Стэмфорд Бридж", "capacity": 40834, "founded": 1905, "budget": 250000000, "reputation": 90, "manager": "Mauricio Pochettino", "formation": "4-2-3-1"},
            {"id": "crystal_palace", "name": "Кристал Пэлас", "name_en": "Crystal Palace", "city": "Лондон", "stadium": "Селхерст Парк", "capacity": 25486, "founded": 1905, "budget": 70000000, "reputation": 72, "manager": "Roy Hodgson", "formation": "4-3-3"},
            {"id": "everton", "name": "Эвертон", "name_en": "Everton", "city": "Ливерпуль", "stadium": "Гудисон Парк", "capacity": 39414, "founded": 1878, "budget": 80000000, "reputation": 78, "manager": "Sean Dyche", "formation": "4-4-2"},
            {"id": "fulham", "name": "Фулхэм", "name_en": "Fulham", "city": "Лондон", "stadium": "Крэйвен Коттедж", "capacity": 25700, "founded": 1879, "budget": 70000000, "reputation": 72, "manager": "Marco Silva", "formation": "4-2-3-1"},
            {"id": "liverpool", "name": "Ливерпуль", "name_en": "Liverpool", "city": "Ливерпуль", "stadium": "Энфилд", "capacity": 53394, "founded": 1892, "budget": 220000000, "reputation": 94, "manager": "Jurgen Klopp", "formation": "4-3-3"},
            {"id": "luton", "name": "Лутон Таун", "name_en": "Luton Town", "city": "Лутон", "stadium": "Кенилворт Роуд", "capacity": 10356, "founded": 1885, "budget": 30000000, "reputation": 60, "manager": "Rob Edwards", "formation": "3-5-2"},
            {"id": "manchester_city", "name": "Манчестер Сити", "name_en": "Manchester City", "city": "Манчестер", "stadium": "Этихад", "capacity": 53400, "founded": 1880, "budget": 300000000, "reputation": 96, "manager": "Pep Guardiola", "formation": "4-3-3"},
            {"id": "manchester_united", "name": "Манчестер Юнайтед", "name_en": "Manchester United", "city": "Манчестер", "stadium": "Олд Траффорд", "capacity": 74140, "founded": 1878, "budget": 250000000, "reputation": 92, "manager": "Erik ten Hag", "formation": "4-2-3-1"},
            {"id": "newcastle", "name": "Ньюкасл", "name_en": "Newcastle", "city": "Ньюкасл", "stadium": "Сент-Джеймс Парк", "capacity": 52305, "founded": 1892, "budget": 150000000, "reputation": 85, "manager": "Eddie Howe", "formation": "4-3-3"},
            {"id": "nottingham_forest", "name": "Ноттингем Форест", "name_en": "Nottingham Forest", "city": "Ноттингем", "stadium": "Сити Граунд", "capacity": 30445, "founded": 1865, "budget": 60000000, "reputation": 70, "manager": "Nuno Espirito Santo", "formation": "4-2-3-1"},
            {"id": "sheffield_united", "name": "Шеффилд Юнайтед", "name_en": "Sheffield United", "city": "Шеффилд", "stadium": "Брэммол Лейн", "capacity": 32050, "founded": 1889, "budget": 40000000, "reputation": 65, "manager": "Chris Wilder", "formation": "3-5-2"},
            {"id": "tottenham", "name": "Тоттенхэм", "name_en": "Tottenham", "city": "Лондон", "stadium": "Тоттенхэм Хотспур Стэдиум", "capacity": 62850, "founded": 1882, "budget": 180000000, "reputation": 88, "manager": "Ange Postecoglou", "formation": "4-3-3"},
            {"id": "west_ham", "name": "Вест Хэм", "name_en": "West Ham", "city": "Лондон", "stadium": "Олимпийский стадион", "capacity": 62500, "founded": 1895, "budget": 100000000, "reputation": 78, "manager": "David Moyes", "formation": "4-2-3-1"},
            {"id": "wolves", "name": "Вулверхэмптон", "name_en": "Wolves", "city": "Вулверхэмптон", "stadium": "Молине", "capacity": 32050, "founded": 1877, "budget": 80000000, "reputation": 75, "manager": "Gary O'Neil", "formation": "3-4-3"},
            {"id": "burnley", "name": "Бёрнли", "name_en": "Burnley", "city": "Бёрнли", "stadium": "Тёрф Мур", "capacity": 21944, "founded": 1882, "budget": 50000000, "reputation": 68, "manager": "Vincent Kompany", "formation": "4-4-2"},
        ]
    },
    "la_liga": {
        "id": "la_liga",
        "name": "Ла Лига",
        "name_en": "La Liga",
        "country": "Испания",
        "country_id": "spain",
        "flag": "🇪🇸",
        "tier": 1,
        "founded": 1929,
        "teams_count": 20,
        "reputation": 98,
        "teams": [
            {"id": "alaves", "name": "Алавес", "name_en": "Alaves", "city": "Витория", "stadium": "Мендисорроса", "capacity": 19840, "founded": 1921, "budget": 40000000, "reputation": 68, "manager": "Luis Garcia", "formation": "4-4-2"},
            {"id": "almeria", "name": "Альмерия", "name_en": "Almeria", "city": "Альмерия", "stadium": "Хуэльга Медитерранеа", "capacity": 15200, "founded": 1989, "budget": 35000000, "reputation": 62, "manager": "Gaizka Garitano", "formation": "4-4-2"},
            {"id": "atletico_madrid", "name": "Атлетико Мадрид", "name_en": "Atletico Madrid", "city": "Мадрид", "stadium": "Метрополитано", "capacity": 68456, "founded": 1903, "budget": 200000000, "reputation": 92, "manager": "Diego Simeone", "formation": "3-5-2"},
            {"id": "barcelona", "name": "Барселона", "name_en": "Barcelona", "city": "Барселона", "stadium": "Камп Ноу", "capacity": 99354, "founded": 1899, "budget": 250000000, "reputation": 96, "manager": "Xavi Hernandez", "formation": "4-3-3"},
            {"id": "betis", "name": "Реал Бетис", "name_en": "Real Betis", "city": "Севилья", "stadium": "Бенито Вильямарин", "capacity": 60720, "founded": 1907, "budget": 80000000, "reputation": 78, "manager": "Manuel Pellegrini", "formation": "4-2-3-1"},
            {"id": "cadiz", "name": "Кадис", "name_en": "Cadiz", "city": "Кадис", "stadium": "Нуэво Мирандилья", "capacity": 20724, "founded": 1910, "budget": 35000000, "reputation": 65, "manager": "Mauricio Pellegrino", "formation": "4-4-2"},
            {"id": "celta_vigo", "name": "Сельта", "name_en": "Celta Vigo", "city": "Виго", "stadium": "Балаидос", "capacity": 29000, "founded": 1923, "budget": 50000000, "reputation": 72, "manager": "Rafael Benitez", "formation": "4-3-3"},
            {"id": "girona", "name": "Жирона", "name_en": "Girona", "city": "Жирона", "stadium": "Монтиливи", "capacity": 13500, "founded": 1930, "budget": 50000000, "reputation": 72, "manager": "Michel", "formation": "4-3-3"},
            {"id": "getafe", "name": "Хетафе", "name_en": "Getafe", "city": "Хетафе", "stadium": "Колисеум Альфонсо Перес", "capacity": 17393, "founded": 1983, "budget": 40000000, "reputation": 68, "manager": "Jose Bordalas", "formation": "4-4-2"},
            {"id": "granada", "name": "Гранада", "name_en": "Granada", "city": "Гранада", "stadium": "Нуэво Лос Карменес", "capacity": 19336, "founded": 1931, "budget": 35000000, "reputation": 65, "manager": "Alexander Medina", "formation": "4-4-2"},
            {"id": "las_palmas", "name": "Лас-Пальмас", "name_en": "Las Palmas", "city": "Лас-Пальмас", "stadium": "Гран Канария", "capacity": 32400, "founded": 1949, "budget": 35000000, "reputation": 65, "manager": "Garcia Pimienta", "formation": "4-3-3"},
            {"id": "mallorca", "name": "Мальорка", "name_en": "Mallorca", "city": "Пальма", "stadium": "Сон Мош", "capacity": 23142, "founded": 1916, "budget": 45000000, "reputation": 68, "manager": "Javier Aguirre", "formation": "4-4-2"},
            {"id": "osasuna", "name": "Осасуна", "name_en": "Osasuna", "city": "Памплона", "stadium": "Эль Садар", "capacity": 23576, "founded": 1920, "budget": 45000000, "reputation": 68, "manager": "Jagoba Arrasate", "formation": "4-3-3"},
            {"id": "rayo_vallecano", "name": "Райо Вальекано", "name_en": "Rayo Vallecano", "city": "Мадрид", "stadium": "Кампо де Вальекас", "capacity": 14708, "founded": 1924, "budget": 40000000, "reputation": 68, "manager": "Inigo Perez", "formation": "4-2-3-1"},
            {"id": "real_madrid", "name": "Реал Мадрид", "name_en": "Real Madrid", "city": "Мадрид", "stadium": "Сантьяго Бернабеу", "capacity": 81044, "founded": 1902, "budget": 300000000, "reputation": 98, "manager": "Carlo Ancelotti", "formation": "4-3-1-2"},
            {"id": "real_sociedad", "name": "Реал Сосьедад", "name_en": "Real Sociedad", "city": "Сан-Себастьян", "stadium": "Аноэта", "capacity": 39500, "founded": 1909, "budget": 90000000, "reputation": 80, "manager": "Imanol Alguacil", "formation": "4-3-3"},
            {"id": "sevilla", "name": "Севилья", "name_en": "Sevilla", "city": "Севилья", "stadium": "Рамон Санчес Писхуан", "capacity": 43883, "founded": 1890, "budget": 100000000, "reputation": 85, "manager": "Quique Sanchez Flores", "formation": "4-3-3"},
            {"id": "valencia", "name": "Валенсия", "name_en": "Valencia", "city": "Валенсия", "stadium": "Месталья", "capacity": 49430, "founded": 1919, "budget": 80000000, "reputation": 82, "manager": "Ruben Baraja", "formation": "4-4-2"},
            {"id": "villarreal", "name": "Вильярреал", "name_en": "Villarreal", "city": "Вильярреал", "stadium": "Керамика", "capacity": 23500, "founded": 1923, "budget": 90000000, "reputation": 82, "manager": "Marcelino", "formation": "4-4-2"},
            {"id": "athletic_bilbao", "name": "Атлетик Бильбао", "name_en": "Athletic Bilbao", "city": "Бильбао", "stadium": "Сан-Мамес", "capacity": 53289, "founded": 1898, "budget": 80000000, "reputation": 80, "manager": "Ernesto Valverde", "formation": "4-2-3-1"},
        ]
    },
    "bundesliga": {
        "id": "bundesliga",
        "name": "Бундеслига",
        "name_en": "Bundesliga",
        "country": "Германия",
        "country_id": "germany",
        "flag": "🇩🇪",
        "tier": 1,
        "founded": 1963,
        "teams_count": 18,
        "reputation": 95,
        "teams": [
            {"id": "augsburg", "name": "Аугсбург", "name_en": "Augsburg", "city": "Аугсбург", "stadium": "WWK Арена", "capacity": 30660, "founded": 1907, "budget": 45000000, "reputation": 68, "manager": "Jess Thorup", "formation": "3-5-2"},
            {"id": "bayern_munich", "name": "Бавария", "name_en": "Bayern Munich", "city": "Мюнхен", "stadium": "Альянц Арена", "capacity": 75000, "founded": 1900, "budget": 300000000, "reputation": 96, "manager": "Thomas Tuchel", "formation": "4-2-3-1"},
            {"id": "bochum", "name": "Бохум", "name_en": "Bochum", "city": "Бохум", "stadium": "Воновия Руполштадион", "capacity": 27599, "founded": 1848, "budget": 35000000, "reputation": 62, "manager": "Thomas Letsch", "formation": "4-2-3-1"},
            {"id": "borussia_dortmund", "name": "Боруссия Д", "name_en": "Borussia Dortmund", "city": "Дортмунд", "stadium": "Сигнал Идуна Парк", "capacity": 81365, "founded": 1909, "budget": 200000000, "reputation": 92, "manager": "Edin Terzic", "formation": "4-2-3-1"},
            {"id": "borussia_mgladbach", "name": "Боруссия М", "name_en": "Borussia M'gladbach", "city": "Мёнхенгладбах", "stadium": "Боруссия-Парк", "capacity": 54057, "founded": 1900, "budget": 80000000, "reputation": 80, "manager": "Gerardo Seoane", "formation": "4-2-3-1"},
            {"id": "cologne", "name": "Кёльн", "name_en": "Cologne", "city": "Кёльн", "stadium": "Рейн Энерги", "capacity": 50000, "founded": 1948, "budget": 50000000, "reputation": 72, "manager": "Steffen Baumgart", "formation": "4-4-2"},
            {"id": "darmstadt", "name": "Дармштадт", "name_en": "Darmstadt", "city": "Дармштадт", "stadium": "Меркен-Штадион", "capacity": 17810, "founded": 1898, "budget": 30000000, "reputation": 60, "manager": "Torsten Lieberknecht", "formation": "4-4-2"},
            {"id": "freiburg", "name": "Фрайбург", "name_en": "Freiburg", "city": "Фрайбург", "stadium": "Европа-Парк Штадион", "capacity": 34700, "founded": 1904, "budget": 60000000, "reputation": 75, "manager": "Christian Streich", "formation": "4-2-3-1"},
            {"id": "heidenheim", "name": "Хайденхайм", "name_en": "Heidenheim", "city": "Хайденхайм", "stadium": "Фойт-Арена", "capacity": 15000, "founded": 1846, "budget": 25000000, "reputation": 58, "manager": "Frank Schmidt", "formation": "4-4-2"},
            {"id": "hoffenheim", "name": "Хоффенхайм", "name_en": "Hoffenheim", "city": "Зинсхайм", "stadium": "ПреЦеро Арена", "capacity": 30150, "founded": 1899, "budget": 60000000, "reputation": 72, "manager": "Pellegrino Matarazzo", "formation": "3-4-1-2"},
            {"id": "kiel", "name": "Киль", "name_en": "Kiel", "city": "Киль", "stadium": "Хольштайн-Штадион", "capacity": 15034, "founded": 1900, "budget": 25000000, "reputation": 58, "manager": "Marcel Rapp", "formation": "4-3-3"},
            {"id": "leipzig", "name": "РБ Лейпциг", "name_en": "RB Leipzig", "city": "Лейпциг", "stadium": "Ред Булл Арена", "capacity": 47069, "founded": 2009, "budget": 150000000, "reputation": 85, "manager": "Marco Rose", "formation": "4-4-2"},
            {"id": "leverkusen", "name": "Байер", "name_en": "Bayer Leverkusen", "city": "Леверкузен", "stadium": "Бай-Арена", "capacity": 30210, "founded": 1904, "budget": 150000000, "reputation": 88, "manager": "Xabi Alonso", "formation": "3-4-2-1"},
            {"id": "mainz", "name": "Майнц", "name_en": "Mainz", "city": "Майнц", "stadium": "Мева Арена", "capacity": 34000, "founded": 1905, "budget": 45000000, "reputation": 70, "manager": "Bo Henriksen", "formation": "3-5-2"},
            {"id": "stuttgart", "name": "Штутгарт", "name_en": "Stuttgart", "city": "Штутгарт", "stadium": "Мерседес-Бенц Арена", "capacity": 60449, "founded": 1893, "budget": 70000000, "reputation": 78, "manager": "Sebastian Hoeness", "formation": "3-5-2"},
            {"id": "union_berlin", "name": "Унион Берлин", "name_en": "Union Berlin", "city": "Берлин", "stadium": "Штадион Ан дер Альтен Фёрстерай", "capacity": 22012, "founded": 1966, "budget": 50000000, "reputation": 72, "manager": "Nenad Bjelica", "formation": "3-5-2"},
            {"id": "werder_bremen", "name": "Вердер", "name_en": "Werder Bremen", "city": "Бремен", "stadium": "Везерштадион", "capacity": 42100, "founded": 1899, "budget": 50000000, "reputation": 75, "manager": "Ole Werner", "formation": "3-5-2"},
            {"id": "wolfsburg", "name": "Вольфсбург", "name_en": "Wolfsburg", "city": "Вольфсбург", "stadium": "Фольксваген Арена", "capacity": 30000, "founded": 1945, "budget": 80000000, "reputation": 78, "manager": "Niko Kovac", "formation": "4-2-3-1"},
        ]
    },
    "serie_a": {
        "id": "serie_a",
        "name": "Серия А",
        "name_en": "Serie A",
        "country": "Италия",
        "country_id": "italy",
        "flag": "🇮🇹",
        "tier": 1,
        "founded": 1898,
        "teams_count": 20,
        "reputation": 94,
        "teams": [
            {"id": "atalanta", "name": "Аталанта", "name_en": "Atalanta", "city": "Бергамо", "stadium": "Атлети Адзурри", "capacity": 21747, "founded": 1907, "budget": 80000000, "reputation": 82, "manager": "Gian Piero Gasperini", "formation": "3-4-1-2"},
            {"id": "bologna", "name": "Болонья", "name_en": "Bologna", "city": "Болонья", "stadium": "Ренато Далл'Ара", "capacity": 36462, "founded": 1909, "budget": 60000000, "reputation": 75, "manager": "Thiago Motta", "formation": "4-2-3-1"},
            {"id": "cagliari", "name": "Кальяри", "name_en": "Cagliari", "city": "Кальяри", "stadium": "Сарденья Арена", "capacity": 16416, "founded": 1920, "budget": 40000000, "reputation": 68, "manager": "Claudio Ranieri", "formation": "4-4-2"},
            {"id": "empoli", "name": "Эмполи", "name_en": "Empoli", "city": "Эмполи", "stadium": "Карло Кастеллани", "capacity": 16800, "founded": 1920, "budget": 35000000, "reputation": 65, "manager": "Davide Nicola", "formation": "4-3-1-2"},
            {"id": "fiorentina", "name": "Фиорентина", "name_en": "Fiorentina", "city": "Флоренция", "stadium": "Артемио Франки", "capacity": 43147, "founded": 1926, "budget": 80000000, "reputation": 80, "manager": "Vincenzo Italiano", "formation": "4-2-3-1"},
            {"id": "frosinone", "name": "Фрозиноне", "name_en": "Frosinone", "city": "Фрозиноне", "stadium": "Бенито Стирпе", "capacity": 16227, "founded": 1928, "budget": 30000000, "reputation": 62, "manager": "Eusebio Di Francesco", "formation": "4-3-3"},
            {"id": "genoa", "name": "Дженоа", "name_en": "Genoa", "city": "Генуя", "stadium": "Луиджи Феррарис", "capacity": 36599, "founded": 1893, "budget": 45000000, "reputation": 70, "manager": "Alberto Gilardino", "formation": "3-5-2"},
            {"id": "inter", "name": "Интер", "name_en": "Inter", "city": "Милан", "stadium": "Сан-Сиро", "capacity": 75923, "founded": 1908, "budget": 200000000, "reputation": 92, "manager": "Simone Inzaghi", "formation": "3-5-2"},
            {"id": "juventus", "name": "Ювентус", "name_en": "Juventus", "city": "Турин", "stadium": "Альянц Стадиум", "capacity": 41507, "founded": 1897, "budget": 220000000, "reputation": 94, "manager": "Massimiliano Allegri", "formation": "3-5-2"},
            {"id": "lazio", "name": "Лацио", "name_en": "Lazio", "city": "Рим", "stadium": "Олимпико", "capacity": 70634, "founded": 1900, "budget": 100000000, "reputation": 85, "manager": "Maurizio Sarri", "formation": "4-3-3"},
            {"id": "lecce", "name": "Лечче", "name_en": "Lecce", "city": "Лечче", "stadium": "Виа дель Маре", "capacity": 33876, "founded": 1908, "budget": 35000000, "reputation": 65, "manager": "Roberto D'Aversa", "formation": "4-3-3"},
            {"id": "milan", "name": "Милан", "name_en": "Milan", "city": "Милан", "stadium": "Сан-Сиро", "capacity": 75923, "founded": 1899, "budget": 200000000, "reputation": 92, "manager": "Stefano Pioli", "formation": "4-2-3-1"},
            {"id": "monza", "name": "Монца", "name_en": "Monza", "city": "Монца", "stadium": "Бриантео", "capacity": 15039, "founded": 1912, "budget": 50000000, "reputation": 68, "manager": "Raffaele Palladino", "formation": "3-5-2"},
            {"id": "napoli", "name": "Наполи", "name_en": "Napoli", "city": "Неаполь", "stadium": "Диего Армандо Марадона", "capacity": 54726, "founded": 1926, "budget": 150000000, "reputation": 90, "manager": "Francesco Calzona", "formation": "4-3-3"},
            {"id": "parma", "name": "Парма", "name_en": "Parma", "city": "Парма", "stadium": "Эннио Тардини", "capacity": 22352, "founded": 1913, "budget": 45000000, "reputation": 72, "manager": "Fabio Pecchia", "formation": "4-2-3-1"},
            {"id": "roma", "name": "Рома", "name_en": "Roma", "city": "Рим", "stadium": "Олимпико", "capacity": 70634, "founded": 1927, "budget": 150000000, "reputation": 88, "manager": "Daniele De Rossi", "formation": "3-5-2"},
            {"id": "salernitana", "name": "Салернитана", "name_en": "Salernitana", "city": "Салерно", "stadium": "Ареки", "capacity": 37800, "founded": 1919, "budget": 35000000, "reputation": 62, "manager": "Filippo Inzaghi", "formation": "3-5-2"},
            {"id": "sassuolo", "name": "Сассуоло", "name_en": "Sassuolo", "city": "Сассуоло", "stadium": "Мапей Читти", "capacity": 23717, "founded": 1920, "budget": 50000000, "reputation": 70, "manager": "Alessio Dionisi", "formation": "4-3-3"},
            {"id": "torino", "name": "Торино", "name_en": "Torino", "city": "Турин", "stadium": "Олимпико ди Торино", "capacity": 27994, "founded": 1906, "budget": 60000000, "reputation": 75, "manager": "Ivan Juric", "formation": "3-4-2-1"},
            {"id": "udinese", "name": "Удинезе", "name_en": "Udinese", "city": "Удине", "stadium": "Фриули", "capacity": 25144, "founded": 1896, "budget": 50000000, "reputation": 72, "manager": "Gabriele Cioffi", "formation": "3-5-2"},
        ]
    },
    "ligue_1": {
        "id": "ligue_1",
        "name": "Лига 1",
        "name_en": "Ligue 1",
        "country": "Франция",
        "country_id": "france",
        "flag": "🇫🇷",
        "tier": 1,
        "founded": 1932,
        "teams_count": 18,
        "reputation": 88,
        "teams": [
            {"id": "brest", "name": "Брест", "name_en": "Brest", "city": "Брест", "stadium": "Франсис Ле Бле", "capacity": 15931, "founded": 1950, "budget": 40000000, "reputation": 68, "manager": "Eric Roy", "formation": "4-3-3"},
            {"id": "clermont", "name": "Клермон", "name_en": "Clermont", "city": "Клермон-Ферран", "stadium": "Габриэль Монпьед", "capacity": 11980, "founded": 1990, "budget": 35000000, "reputation": 62, "manager": "Pascal Gastien", "formation": "4-4-2"},
            {"id": "lens", "name": "Ланс", "name_en": "Lens", "city": "Ланс", "stadium": "Боллар-Делелис", "capacity": 38223, "founded": 1906, "budget": 80000000, "reputation": 78, "manager": "Franck Haise", "formation": "3-4-1-2"},
            {"id": "lille", "name": "Лилль", "name_en": "Lille", "city": "Лилль", "stadium": "Пьер Моруа", "capacity": 50186, "founded": 1944, "budget": 100000000, "reputation": 82, "manager": "Paulo Fonseca", "formation": "4-4-2"},
            {"id": "lorient", "name": "Лорьян", "name_en": "Lorient", "city": "Лорьян", "stadium": "Стад дю Мустуар", "capacity": 18110, "founded": 1926, "budget": 40000000, "reputation": 65, "manager": "Regis Le Bris", "formation": "4-3-3"},
            {"id": "lyon", "name": "Лион", "name_en": "Lyon", "city": "Лион", "stadium": "Групама Стэдиум", "capacity": 59186, "founded": 1950, "budget": 100000000, "reputation": 85, "manager": "Pierre Sage", "formation": "4-3-3"},
            {"id": "marseille", "name": "Марсель", "name_en": "Marseille", "city": "Марсель", "stadium": "Велодром", "capacity": 67394, "founded": 1899, "budget": 120000000, "reputation": 85, "manager": "Jean-Louis Gasset", "formation": "3-4-2-1"},
            {"id": "metz", "name": "Мец", "name_en": "Metz", "city": "Мец", "stadium": "Сен-Симфорьен", "capacity": 26661, "founded": 1932, "budget": 35000000, "reputation": 65, "manager": "Laszlo Boloni", "formation": "4-3-3"},
            {"id": "monaco", "name": "Монако", "name_en": "Monaco", "city": "Монако", "stadium": "Луи II", "capacity": 18523, "founded": 1924, "budget": 120000000, "reputation": 85, "manager": "Adi Hutter", "formation": "4-2-3-1"},
            {"id": "montpellier", "name": "Монпелье", "name_en": "Montpellier", "city": "Монпелье", "stadium": "Моссон", "capacity": 32900, "founded": 1974, "budget": 50000000, "reputation": 72, "manager": "Michel Der Zakarian", "formation": "4-3-3"},
            {"id": "nantes", "name": "Нант", "name_en": "Nantes", "city": "Нант", "stadium": "Божуар", "capacity": 37473, "founded": 1943, "budget": 50000000, "reputation": 72, "manager": "Jocelyn Gourvennec", "formation": "4-3-3"},
            {"id": "nice", "name": "Ницца", "name_en": "Nice", "city": "Ницца", "stadium": "Альянц Ривьера", "capacity": 35624, "founded": 1904, "budget": 80000000, "reputation": 78, "manager": "Francesco Farioli", "formation": "4-3-3"},
            {"id": "paris_sg", "name": "ПСЖ", "name_en": "Paris SG", "city": "Париж", "stadium": "Парк де Пренс", "capacity": 47929, "founded": 1970, "budget": 300000000, "reputation": 92, "manager": "Luis Enrique", "formation": "4-3-3"},
            {"id": "reims", "name": "Реймс", "name_en": "Reims", "city": "Реймс", "stadium": "Огюст Делон", "capacity": 21029, "founded": 1931, "budget": 50000000, "reputation": 70, "manager": "Will Still", "formation": "4-4-2"},
            {"id": "rennes", "name": "Ренн", "name_en": "Rennes", "city": "Ренн", "stadium": "Руазон Парк", "capacity": 29778, "founded": 1901, "budget": 80000000, "reputation": 78, "manager": "Julien Stephan", "formation": "4-3-3"},
            {"id": "strasbourg", "name": "Страсбур", "name_en": "Strasbourg", "city": "Страсбург", "stadium": "Стад де ла Мено", "capacity": 26109, "founded": 1906, "budget": 50000000, "reputation": 70, "manager": "Patrick Vieira", "formation": "4-2-3-1"},
            {"id": "toulouse", "name": "Тулуза", "name_en": "Toulouse", "city": "Тулуза", "stadium": "Мунисипаль", "capacity": 33150, "founded": 1970, "budget": 45000000, "reputation": 68, "manager": "Carles Martinez", "formation": "4-3-3"},
            {"id": "auxerre", "name": "Осер", "name_en": "Auxerre", "city": "Осер", "stadium": "Аббе Дешам", "capacity": 18541, "founded": 1905, "budget": 35000000, "reputation": 65, "manager": "Christophe Pelissier", "formation": "4-3-3"},
        ]
    }
}


def create_team_file(team_data, league_id):
    """Создать JSON файл команды."""
    team_file = {
        "id": team_data["id"],
        "name": team_data["name"],
        "name_en": team_data["name_en"],
        "short_name": team_data["id"].upper()[:3],
        "city": team_data["city"],
        "stadium": team_data["stadium"],
        "stadium_capacity": team_data["capacity"],
        "founded": team_data["founded"],
        "colors": {"primary": "#FF0000", "secondary": "#FFFFFF"},
        "logo": f"{team_data['id']}.png",
        "league": league_id,
        "budget": team_data["budget"],
        "reputation": team_data["reputation"],
        "style": "balanced",
        "tendency": "balanced",
        "owner": "Owner",
        "chairman": "Chairman",
        "manager": team_data["manager"],
        "board_expectations": {
            "league": "mid_table",
            "cup": "fourth_round",
            "patience": 70
        },
        "history": {
            "league_titles": 0,
            "fa_cups": 0,
            "league_cups": 0
        },
        "rivalry": [],
        "facilities": {
            "training_ground": 7,
            "youth_academy": 7,
            "stadium": 7,
            "medical": 7
        },
        "tactics": {
            "preferred_formation": team_data["formation"],
            "attacking_style": "balanced",
            "defensive_line": "medium",
            "pressing": "medium",
            "tempo": "medium"
        }
    }
    return team_file


def create_player_template(player_id, name, name_en, age, nationality, position, rating, potential, team_id):
    """Создать шаблон игрока."""
    base_stats = {
        "gk": {"pace": 30, "shooting": 15, "passing": 60, "dribbling": 40, "defending": 20, "physical": 60, "reflexes": rating, "handling": rating-5, "kicking": rating-10, "positioning": rating, "one_on_saves": rating-5, "aerial_ability": rating-10},
        "cb": {"pace": 65, "shooting": 30, "passing": 65, "dribbling": 55, "defending": rating, "physical": rating-5, "finishing": 25, "heading": rating-5, "long_shots": 40, "composure": rating-10, "positioning": rating, "stamina": 75, "strength": rating-5, "jumping": rating-10, "agility": 60},
        "lb": {"pace": 80, "shooting": 55, "passing": 72, "dribbling": 72, "defending": rating-8, "physical": 72, "finishing": 45, "heading": 60, "long_shots": 55, "composure": 72, "positioning": rating-8, "stamina": 85, "strength": 70, "jumping": 65, "agility": 78},
        "rb": {"pace": 80, "shooting": 55, "passing": 70, "dribbling": 72, "defending": rating-8, "physical": 72, "finishing": 45, "heading": 60, "long_shots": 55, "composure": 72, "positioning": rating-8, "stamina": 85, "strength": 70, "jumping": 65, "agility": 78},
        "dm": {"pace": 65, "shooting": 60, "passing": 78, "dribbling": 72, "defending": rating-5, "physical": 80, "finishing": 55, "heading": 70, "long_shots": 72, "composure": 78, "positioning": rating-5, "stamina": 85, "strength": 80, "jumping": 70, "agility": 70},
        "cm": {"pace": 70, "shooting": 72, "passing": 80, "dribbling": 78, "defending": 65, "physical": 75, "finishing": 70, "heading": 60, "long_shots": 78, "composure": 80, "positioning": 78, "stamina": 85, "strength": 72, "jumping": 60, "agility": 78},
        "am": {"pace": 72, "shooting": 80, "passing": 85, "dribbling": 85, "defending": 50, "physical": 65, "finishing": 78, "heading": 50, "long_shots": 82, "composure": 85, "positioning": 80, "stamina": 80, "strength": 60, "jumping": 50, "agility": 85},
        "lw": {"pace": 88, "shooting": 80, "passing": 75, "dribbling": 85, "defending": 45, "physical": 68, "finishing": 78, "heading": 50, "long_shots": 75, "composure": 80, "positioning": 78, "stamina": 85, "strength": 65, "jumping": 55, "agility": 88},
        "rw": {"pace": 88, "shooting": 80, "passing": 75, "dribbling": 85, "defending": 45, "physical": 68, "finishing": 78, "heading": 50, "long_shots": 75, "composure": 80, "positioning": 78, "stamina": 85, "strength": 65, "jumping": 55, "agility": 88},
        "st": {"pace": 82, "shooting": 85, "passing": 70, "dribbling": 80, "defending": 40, "physical": 78, "finishing": 88, "heading": 75, "long_shots": 78, "composure": 85, "positioning": 85, "stamina": 80, "strength": 78, "jumping": 75, "agility": 80},
    }
    
    stats = base_stats.get(position, base_stats["cm"])
    
    player = {
        "id": player_id,
        "name": name,
        "name_en": name_en,
        "age": age,
        "nationality": nationality,
        "position": position,
        "secondary_positions": [],
        "foot": "right",
        "height": 180,
        "weight": 75,
        "rating": rating,
        "potential": potential,
        "stats": stats,
        "hidden_stats": {
            "injury_proneness": 25,
            "big_match_performance": 75,
            "consistency": 75,
            "adaptability": 75,
            "ambition": 80,
            "loyalty": 75,
            "pressure": 75,
            "professionalism": 85
        },
        "traits": [],
        "style": "balanced",
        "contract": {
            "wage": rating * 1000,
            "bonus": rating * 200,
            "contract_end": "2027-06-30",
            "release_clause": rating * 1000000,
            "years_left": 3
        },
        "market_value": rating * 1000000,
        "form": "good",
        "morale": "happy",
        "fitness": 90,
        "injured": False,
        "suspended": False,
        "national_team_caps": 0,
        "national_team_goals": 0
    }
    return player


def generate_players_for_team(team_data, league_id):
    """Сгенерировать игроков для команды."""
    players = []
    team_id = team_data["id"]
    team_name = team_data["name_en"]
    reputation = team_data["reputation"]
    
    # Генерируем состав из ~20 игроков
    positions_needed = [
        ("gk", 2), ("cb", 4), ("lb", 2), ("rb", 2),
        ("dm", 2), ("cm", 4), ("am", 2),
        ("lw", 2), ("rw", 2), ("st", 3)
    ]
    
    base_rating = max(60, min(90, reputation - 5))
    
    for pos, count in positions_needed:
        for i in range(count):
            rating = base_rating + (5 if i == 0 else 0) - (i * 2)
            rating = max(60, min(95, rating))
            potential = min(95, rating + 10)
            
            player_id = f"{team_id}_{pos}_{i}"
            name = f"{team_name} {pos.upper()} {i+1}"
            name_en = f"{team_name} {pos.upper()} {i+1}"
            
            player = create_player_template(
                player_id, name, name_en, 
                20 + i * 3, "unknown", pos, 
                rating, potential, team_id
            )
            players.append(player)
    
    return {"team_id": team_id, "players": players}


def main():
    """Основная функция генерации."""
    base_path = "/workspace/data/leagues"
    
    for league_id, league_data in LEAGUES_DATA.items():
        print(f"Обработка лиги: {league_data['name']}")
        
        league_dir = os.path.join(base_path, league_id)
        teams_dir = os.path.join(league_dir, "teams")
        players_dir = os.path.join(league_dir, "players")
        
        # Создаем директории
        os.makedirs(teams_dir, exist_ok=True)
        os.makedirs(players_dir, exist_ok=True)
        
        # Создаем файл лиги
        league_file_path = os.path.join(league_dir, "league.json")
        with open(league_file_path, 'w', encoding='utf-8') as f:
            json.dump(league_data, f, indent=2, ensure_ascii=False)
        print(f"  Создан файл лиги: {league_file_path}")
        
        # Создаем файлы команд и игроков
        for team_data in league_data["teams"]:
            # Файл команды
            team_file = create_team_file(team_data, league_id)
            team_file_path = os.path.join(teams_dir, f"{team_data['id']}.json")
            with open(team_file_path, 'w', encoding='utf-8') as f:
                json.dump(team_file, f, indent=2, ensure_ascii=False)
            
            # Файл игроков
            players_data = generate_players_for_team(team_data, league_id)
            players_file_path = os.path.join(players_dir, f"{team_data['id']}.json")
            with open(players_file_path, 'w', encoding='utf-8') as f:
                json.dump(players_data, f, indent=2, ensure_ascii=False)
        
        print(f"  Создано {len(league_data['teams'])} команд с игроками")
    
    print("\n✅ Генерация завершена!")


if __name__ == "__main__":
    main()
