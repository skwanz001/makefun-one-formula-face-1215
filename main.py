import os

TEXT = """FACE Mara Venn,34: long oval;wide-set grey-green eyes one eye-width apart;straight low brows;narrow straight nose;small mouth,full lower lip;mole under her-left eye;nose freckles;olive porous skin;center-part black jaw-bob,widow's peak.
STYLE+LIGHT: matte gouache,dry-brush grain;only #E8DCC8 #1E2A32 #B5542D #7A8B6F #D9A441;3200K key cam-left 45°,soft shadow right,cool rim cam-right hair;low contrast,no glow/beauty filter.
TEMPLATE verbatim FACE+STYLE,slots: [FACE]+[STYLE+LIGHT]+[SCENE=bone wall]+[POSE=chin level,gaze lens]+[WARDROBE=rust coat]+[CAMERA=85mm chest-up]+same seed. New face=replace FACE only. Negative: beautified,long hair,blue eyes,extra mole.
SCENES 1 rainy tram,rust coat—left mole,grey-green eyes,bob. 2 library,sage sweater—peak,freckles,small mouth. 3 rooftop pigeons,ink jacket—oval,wide-set eyes,left mole.
CHECK NO=regenerate: left mole only? eye colour/spacing? jaw-bob/center-part? 5 hexes only? key left,rim/shadow right? grain not plastic? 5 fingers,ears hidden?"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
