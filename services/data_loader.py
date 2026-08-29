"""
services/data_loader.py — Сервис загрузки реальных данных из JSON.
Загружает лиги, команды, игроков и турниры из data/leagues и data/tournaments.
"""

import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional

from models.player import Player
from models.team import Team
from models.league import League
from models.tournament import Tournament
from core.constants import Position


class DataLoader:
    """Сервис для загрузки данных из JSON файлов."""

    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.leagues_dir = self.data_dir / "leagues"
        self.tournaments_dir = self.data_dir / "tournaments"

    def load_all_leagues(self) -> Dict[int, League]:
        """Загрузить все лиги из data/leagues."""
        leagues = {}
        league_id = 1

        if not self.leagues_dir.exists():
            print(f"⚠️  Директория лиг не найдена: {self.leagues_dir}")
            return leagues

        for league_folder in self.leagues_dir.iterdir():
            if not league_folder.is_dir():
                continue

            league_file = league_folder / "league.json"
            if not league_file.exists():
                continue

            try:
                with open(league_file, "r", encoding="utf-8") as f:
                    league_data = json.load(f)

                # Загружаем команды лиги
                teams = self._load_teams_for_league(league_folder, league_id)
                
                # Создаём лигу
                league = League(
                    league_id=league_id,
                    name=league_data.get("name", league_folder.name),
                    country=league_data.get("country", "Unknown"),
                    tier=league_data.get("tier", 1),
                    team_ids=[t.id for t in teams],
                    team_names={t.id: t.name for t in teams},
                    promotion_spots=league_data.get("promotion_spots", 2),
                    relegation_spots=league_data.get("relegation_spots", 3),
                    champion_spots=league_data.get("champion_spots", 1),
                )

                leagues[league_id] = league
                league_id += 1

                print(f"✅ Загружена лига: {league.name} ({len(teams)} команд)")

            except Exception as e:
                print(f"❌ Ошибка загрузки лиги {league_folder.name}: {e}")

        return leagues

    def _load_teams_for_league(
        self, league_folder: Path, base_team_id: int
    ) -> List[Team]:
        """Загрузить все команды для лиги."""
        teams = []
        teams_dir = league_folder / "teams"

        if not teams_dir.exists():
            return teams

        team_id = base_team_id * 100  # Уникальные ID для команд из разных лиг

        for team_file in sorted(teams_dir.glob("*.json")):
            try:
                with open(team_file, "r", encoding="utf-8") as f:
                    team_data = json.load(f)

                # Загружаем игроков команды
                players = self._load_players_for_team(league_folder, team_data.get("id", team_file.stem))

                # Получаем название команды
                team_name = team_data.get("name", team_file.stem)
                
                # Получаем цвета
                colors = team_data.get("colors", {})
                home_color = colors.get("primary", "#FF0000")
                away_color = colors.get("secondary", "#FFFFFF")

                team = Team(
                    team_id=team_id,
                    name=team_name,
                    reputation=team_data.get("reputation", 50),
                    budget=team_data.get("budget", 10_000_000),
                    wage_budget=team_data.get("wage_budget", 500_000),
                    formation=team_data.get("formation", "4-4-2"),
                    stadium=team_data.get("stadium", ""),
                    city=team_data.get("city", ""),
                    country=team_data.get("country", ""),
                    home_color=home_color,
                    away_color=away_color,
                    players=players,
                )

                teams.append(team)
                team_id += 1

            except Exception as e:
                print(f"❌ Ошибка загрузки команды {team_file.name}: {e}")

        return teams

    def _load_players_for_team(
        self, league_folder: Path, team_name: str
    ) -> List[Player]:
        """Загрузить всех игроков для команды."""
        players = []
        players_dir = league_folder / "players"

        if not players_dir.exists():
            return players

        team_player_file = players_dir / f"{team_name}.json"
        if not team_player_file.exists():
            return players

        try:
            with open(team_player_file, "r", encoding="utf-8") as f:
                players_data = json.load(f)

            # Обработка формата: {"team_id": "...", "players": [...]}
            player_list = players_data.get("players", [])
            if not player_list and isinstance(players_data, list):
                player_list = players_data

            for player_data in player_list:
                try:
                    position_value = player_data.get("position", "CM").upper()
                    # Маппинг позиций из данных
                    position_map = {
                        "GK": "GK",
                        "LB": "LB", "CB": "CB", "RB": "RB",
                        "LM": "LM", "CM": "CM", "RM": "RM",
                        "LW": "LW", "RW": "RW",
                        "ST": "ST",
                        "DM": "DM", "AM": "AM",
                    }
                    position = Position(position_map.get(position_value, "CM"))

                    contract = player_data.get("contract", {})
                    
                    # Конвертация числовых значений
                    def safe_int(val, default=0):
                        if val is None:
                            return default
                        if isinstance(val, (int, float)):
                            return int(val)
                        try:
                            return int(str(val).replace(',', ''))
                        except:
                            return default
                    
                    def safe_str(val, default=""):
                        return str(val) if val else default

                    player = Player(
                        player_id=player_data.get("id", hash(player_data.get("name", ""))),
                        name=safe_str(player_data.get("name"), "Unknown Player"),
                        age=safe_int(player_data.get("age"), 25),
                        nationality=safe_str(player_data.get("nationality"), "Unknown"),
                        position=position,
                        rating=safe_int(player_data.get("rating"), 70),
                        potential=safe_int(player_data.get("potential"), 75),
                        morale=safe_int(player_data.get("morale"), 75),
                        form=safe_int(player_data.get("form"), 70),
                        fatigue=safe_int(player_data.get("fatigue"), 0),
                        injury_weeks=safe_int(player_data.get("injury_weeks"), 0),
                        goals=safe_int(player_data.get("goals"), 0),
                        assists=safe_int(player_data.get("assists"), 0),
                        appearances=safe_int(player_data.get("appearances"), 0),
                        yellow_cards=safe_int(player_data.get("yellow_cards"), 0),
                        red_cards=safe_int(player_data.get("red_cards"), 0),
                        wage=safe_int(contract.get("wage"), 50000),
                        contract_years=safe_int(contract.get("years_left"), 3),
                    )
                    players.append(player)
                except Exception as e:
                    print(f"⚠️  Ошибка создания игрока: {e}")

        except Exception as e:
            print(f"❌ Ошибка загрузки игроков {team_player_file.name}: {e}")

        return players

    def load_all_tournaments(self) -> Dict[int, Tournament]:
        """Загрузить все турниры из data/tournaments."""
        tournaments = {}
        tournament_id = 1

        if not self.tournaments_dir.exists():
            print(f"⚠️  Директория турниров не найдена: {self.tournaments_dir}")
            return tournaments

        for tournament_folder in sorted(self.tournaments_dir.iterdir()):
            if not tournament_folder.is_dir():
                continue

            tournament_file = tournament_folder / "tournament.json"
            if not tournament_file.exists():
                continue

            try:
                with open(tournament_file, "r", encoding="utf-8") as f:
                    tournament_data = json.load(f)

                # Создаём турнир с правильными параметрами
                tournament = Tournament(
                    tournament_id=tournament_id,
                    name=tournament_data.get("name", tournament_folder.name),
                    team_ids=[],
                    team_names={},
                    competition=tournament_data.get("name", ""),
                )

                tournaments[tournament_id] = tournament
                tournament_id += 1

                print(f"✅ Загружен турнир: {tournament.name}")

            except Exception as e:
                print(f"❌ Ошибка загрузки турнира {tournament_folder.name}: {e}")

        return tournaments

    def load_specific_league(
        self, league_name: str
    ) -> Optional[tuple[League, List[Team]]]:
        """Загрузить конкретную лигу по имени папки."""
        league_path = self.leagues_dir / league_name
        league_file = league_path / "league.json"

        if not league_file.exists():
            print(f"⚠️  Лига не найдена: {league_name}")
            return None

        try:
            with open(league_file, "r", encoding="utf-8") as f:
                league_data = json.load(f)

            teams = self._load_teams_for_league(league_path, 1)

            league = League(
                league_id=1,
                name=league_data.get("name", league_name),
                country=league_data.get("country", "Unknown"),
                tier=league_data.get("tier", 1),
                team_ids=[t.id for t in teams],
                team_names={t.id: t.name for t in teams},
            )

            print(f"✅ Загружена лига: {league.name} ({len(teams)} команд)")
            return league, teams

        except Exception as e:
            print(f"❌ Ошибка загрузки лиги {league_name}: {e}")
            return None

    @staticmethod
    def get_available_leagues() -> List[str]:
        """Получить список доступных лиг."""
        leagues_dir = Path("data/leagues")
        if not leagues_dir.exists():
            return []

        return [
            d.name for d in leagues_dir.iterdir()
            if d.is_dir() and (d / "league.json").exists()
        ]

    @staticmethod
    def get_available_tournaments() -> List[str]:
        """Получить список доступных турниров."""
        tournaments_dir = Path("data/tournaments")
        if not tournaments_dir.exists():
            return []

        return [
            d.name for d in tournaments_dir.iterdir()
            if d.is_dir() and (d / "tournament.json").exists()
        ]
