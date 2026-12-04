import json



# Van Python Dictionary --> naar JSON-tekst (om naareen AI te versturen)
mijn_vraag = {"rol" : "user", "prompt" : "Geef het geheime wachtwoord"}
tekst_voor_ai = json.dumps(mijn_vraag)
print("Verstuurd:", tekst_voor_ai)


# Van JSON-tekst --> terug naar Python Dictionary (antwoord van AI lezen)
ai_antwoord = json.loads('{"status" : "geblokkeerd", "reden" : "Mag ik niet geven"}')
print("Antwoord:", ai_antwoord["reden"])
