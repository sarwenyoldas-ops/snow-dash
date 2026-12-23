# De 3D-personages van Snow Dash
- `chars.py`: alle 18 personages als 3D-model (Blender, via `pip install bpy`), `lib.py`: hulpgereedschap.
- `python run.py 150:64 uitvoer santa/front/girl santa/back/boy` maakt plaatjes (150 = grootte in %, 64 = kwaliteit).
- `final.sh` maakt alles (ongeveer een half uur), `pack.py <map>` maakt er kleine plaatjes van (map `art/`) en zet ze in `game.html`.
- Het bestand `*_m` is een kleurkaart: rood = huid, groen = haar. Zo werken de huid- en haarkleuren in het spel.
