import json
from datetime import datetime, timezone

import a2s

SERVER_IP = "37.72.171.158"
SERVER_PORT = 50576

ADDRESS = (SERVER_IP, SERVER_PORT)

def now_utc():
    return datetime.now(timezone.utc).isoformat()

try:
    info = a2s.info(ADDRESS, timeout=5.0)
    players = a2s.players(ADDRESS, timeout=5.0)

    player_list = []

    for player in players:
        name = player.name.strip()

        if name:
            player_list.append({
                "name": name,
                "score": player.score,
                "duration_seconds": round(player.duration)
            })

    data = {
        "online": True,
        "checked_at": now_utc(),
        "server_ip": SERVER_IP,
        "server_port": SERVER_PORT,
        "server_name": info.server_name,
        "map": info.map_name,
        "players_online": info.player_count,
        "max_players": info.max_players,
        "players": player_list
    }

except Exception as e:
    data = {
        "online": False,
        "checked_at": now_utc(),
        "server_ip": SERVER_IP,
        "server_port": SERVER_PORT,
        "players_online": 0,
        "max_players": None,
        "players": [],
        "error": str(e)
    }

with open("status.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
