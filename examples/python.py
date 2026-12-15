import os

from crawlora_nhl import NHLClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with NHLClient(api_key=api_key) as client:
    club_schedule = client.club_schedule(team='TOR', season='20252026')
    print('club_schedule', club_schedule)
    player = client.player(player_id='8478402')
    print('player', player)
