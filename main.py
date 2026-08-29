#!/usr/bin/env python3
"""Game Manager — Текстовый футбольный менеджер с реальными данными"""

import sys
import os
import signal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.console import ConsoleUI
from ui.menus.main_menu import MainMenu
from ui.menus.club_menu import ClubMenu
from ui.menus.match_menu import MatchMenu
from ui.menus.tactics_menu import TacticsMenu
from ui.menus.transfers_menu import TransfersMenu
from ui.menus.finance_menu import FinanceMenu
from ui.menus.news_menu import NewsMenu
from ui.menus.season_menu import SeasonMenu
from services.data_loader import DataLoader


def setup_signal_handlers():
    signal.signal(signal.SIGINT, lambda *_: (print("\n\nДо свидания! 👋"), sys.exit(0)))


def new_game_flow(console: ConsoleUI):
    """Новая игра: выбор лиги и клуба из реальных данных."""
    console.clear()
    console.print_header("⚽ НОВАЯ ИГРА ⚽")

    # Загружаем доступные лиги
    data_loader = DataLoader()
    available_leagues = data_loader.get_available_leagues()

    if not available_leagues:
        console.print_error("Нет доступных лиг. Проверьте наличие данных в data/leagues/")
        console.wait_for_key()
        return

    console.print("[bold]Выберите лигу:[/]\n")
    
    league_names = {
        "premier_league": "🏴󠁧󠁢󠁥󠁮󠁧󠁿 Премьер-лига (Англия)",
        "la_liga": "🇪🇸 Ла Лига (Испания)",
        "bundesliga": "🇩🇪 Бундеслига (Германия)",
        "serie_a": "🇮🇹 Серия А (Италия)",
        "ligue_1": "🇫🇷 Лига 1 (Франция)",
    }

    for i, league_id in enumerate(available_leagues, 1):
        name = league_names.get(league_id, league_id)
        console.print(f"  [cyan]{i}.[/] {name}")

    console.print()
    choice = console.input("[bold]Ваш выбор: [/]")
    
    try:
        idx = int(choice) - 1
        if 0 <= idx < len(available_leagues):
            selected_league_id = available_leagues[idx]
            
            # Загружаем лигу с командами
            console.print(f"\nЗагрузка лиги...")
            result = data_loader.load_specific_league(selected_league_id)
            
            if not result:
                console.print_error("Не удалось загрузить лигу")
                console.wait_for_key()
                return
                
            league, teams = result
            
            console.print_success(f"✅ {league.name} загружена ({len(teams)} команд)")
            console.print("\n[bold]Выберите клуб:[/]\n")
            
            # Показываем команды с их рейтингом
            for i, team in enumerate(sorted(teams, key=lambda t: t.reputation, reverse=True), 1):
                console.print(f"  [cyan]{i}.[/] {team.name} (рейтинг: {team.reputation}, бюджет: €{team.budget:,})")
            
            console.print()
            team_choice = console.input("[bold]Ваш выбор: [/]")
            
            try:
                team_idx = int(team_choice) - 1
                if 0 <= team_idx < len(teams):
                    selected_team = sorted(teams, key=lambda t: t.reputation, reverse=True)[team_idx]
                    console.print_success(f"Вы выбрали: {selected_team.name}")
                    console.print(f"Стадион: {selected_team.stadium}")
                    console.print(f"Город: {selected_team.city}")
                    console.print(f"Бюджет: €{selected_team.budget:,}")
                    console.print(f"Рейтинг: {selected_team.reputation}")
                    console.print(f"Игроков: {selected_team.squad_size}")
                    console.wait_for_key()

                    club_menu = ClubMenu(console, {"club_name": selected_team.name, "team": selected_team})
                    club_menu.run()
                else:
                    console.print_error("Неверный номер")
            except ValueError:
                console.print_error("Введите число")
        else:
            console.print_error("Неверный номер")
    except ValueError:
        console.print_error("Введите число")


def load_game_flow(console: ConsoleUI):
    """Загрузка игры."""
    console.clear()
    console.print_header("📂 ЗАГРУЗКА ИГРЫ")
    console.print("[dim]Сохранённые игры не найдены.[/]")
    console.wait_for_key()


def settings_flow(console: ConsoleUI):
    """Настройки."""
    console.clear()
    console.print_header("⚙️ НАСТРОЙКИ")
    console.print("[dim]Настройки будут доступны в следующей версии.[/]")
    console.wait_for_key()


def about_flow(console: ConsoleUI):
    """Об игре."""
    console.clear()
    console.print_header("ℹ️ ОБ ИГРЕ")
    console.print("""
[bold]FOOTBALL MANAGER 2026[/bold]

Симулятор менеджера футбольного клуба с РЕАЛЬНЫМИ данными!
Управляйте реальными клубами из топ-5 лиг Европы!

[bold cyan]Возможности:[/]
• 🏴󠁧󠁢󠁥󠁮󠁧󠁿 Премьер-лига (20 команд)
• 🇪🇸 Ла Лига (20 команд)
• 🇩🇪 Бундеслига (18 команд)
• 🇮🇹 Серия А (20 команд)
• 🇫🇷 Лига 1 (18 команд)
• Лига Чемпионов и Лига Европы
• Национальные кубки
• Реальные игроки с характеристиками
• Трансферы и скаутинг
• Финансы и инфраструктура
• Обучение молодёжи
• Проведение матчей в реальном времени
• Новости и пресс-конференции

[dim]Версия 3.0.0 MEGA | 2026 | Real Data Edition[/]
""")
    console.wait_for_key()


def main():
    setup_signal_handlers()

    console = ConsoleUI()

    while True:
        try:
            console.clear()
            menu = MainMenu(console)
            result = menu.run()

            if result == "exit":
                print("\nДо свидания! 👋")
                break
            elif result == "new_game":
                new_game_flow(console)
            elif result == "load_game":
                load_game_flow(console)
            elif result == "settings":
                settings_flow(console)
            else:
                about_flow(console)

        except KeyboardInterrupt:
            print("\n\nДо свидания! 👋")
            break
        except Exception as e:
            console.print_error(f"Ошибка: {e}")
            console.wait_for_key()


if __name__ == "__main__":
    main()
