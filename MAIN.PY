meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "BRB": "Ya vengo devuelta ",
            "AGGRO": "ponerse agresivo/enojado ",
            "SHEESH": " ligera desaprobación"
            }

print(meme_dict.keys())

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict.keys():
    # ¿Qué debemos hacer si se encuentra la palabra?
    print(meme_dict[word])
else:
    print(" No encontre esa palabra")
    # ¿Qué hacer si no se encuentra la palabra?
