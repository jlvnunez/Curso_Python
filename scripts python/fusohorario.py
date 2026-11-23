from datetime import datetime
from zoneinfo import ZoneInfo

lisboa = ZoneInfo("Europe/Lisbon")
sp = ZoneInfo("America/Sao_Paulo")
for dia in (17, 31):
    jogo = datetime(2026, 10, dia, 20, tzinfo=lisboa)
    print(jogo.astimezone(sp))



