
anime = ["blackclover", "sololeveling", "aot"]

# Black cloveerrr
blackclover = ["Asta", "Yami", "Noelle", "Wizardking"]

Asta = ["Anti magic", "Future Wizard King", "Loves sister Lily"]
Yami = ["Dark magic", "Dimension Slash", "likes poop time"]
Noelle = ["Water magic", "Likes Asta"]
Wizardking = ["Time magic", "Reincarnation", "Silly personality"]

# larpp anime
sololeveling = ["Sung Jinwoo", "Cha Hai In", "Beru", "Igris", "Bellion"]

SungJinwoo = ["Shadow Monarch", "System", "Arise", "Extract", "E class?"]
ChaHaiIn = ["Sense on smell", "Pierce", "Loves Jinwoo the goat"]
Beru = ["Antking", "Fly", "Acid", "Loyal to the goat"]
Igris = ["Red knight", "Jinwoo's right hand", "Greatsword"]
Bellion = ["Strongest Shadow", "Right hand of the true shadow monarch"]

# AOT 
aot = ["Eren", "Mikasa", "Levi", "Reiner"]

Eren = ["Tatakae", "Founding titan", "Attack titan", "Villain of the story?"]
Mikasa = ["Ackerman", "Strong individual w/o titan shifting", "likes eren"]
Levi = ["Akerman", "Strongest soldier", "has a cleaning syndrome"]
Reiner = ["Armored titan", "traidor", "cares for Falco"]


blackclover = {
    "Asta": Asta,
    "Yami": Yami,
    "Noelle": Noelle,
    "Wizardking": Wizardking
}

sololeveling = {
    "Sung Jinwoo": SungJinwoo,
    "Cha Hai In": ChaHaiIn,
    "Beru": Beru,
    "Igris": Igris,
    "Bellion": Bellion
}

aot = {
    "Eren": Eren,
    "Mikasa": Mikasa,
    "Levi": Levi,
    "Reiner": Reiner
}

# MAIN DICTIONARY
acm = {
    "blackclover": blackclover,
    "sololeveling": sololeveling,
    "aot": aot
}

print("=== 1. Going down one level at a time ===")
print(acm["blackclover"]["Asta"][1])

print()
print("=== 2. Loop level 1: Anime ===")
for title in acm:
    print(title)

print()
print("=== 3. Loop levels 1-2: Anime and characters ===")
for title, characters in acm.items():
    print(title)
    for character in characters:
        print(" -", character)

print()
print("=== 4. Loop ALL levels ===")
for title, characters in acm.items():
    print(title)
    for name, info in characters.items():
        print("  " + name)
        print("    Abilities:")
        for ability in info:
            print("     -", ability)

print()
print("=== 5. Count every character ===")
count = 0

for characters in acm.values():
    for name in characters:
        count = count + 1

print("Total characters:", count)