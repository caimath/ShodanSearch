import json

with open('info.json', 'r', encoding='utf-8') as fichier:
    donnees = json.load(fichier)

print("Ports ouverts:", donnees['ports'])
print("ip_str:", donnees['ip_str'])