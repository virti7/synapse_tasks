target_word = "LUMOS"
runes = ['L', 'A', 'U', 'M', 'O', 'S']  #any input letter sequence can be taken

target_letters = list(target_word.upper())
collected = []
found_step = -1  # if Hermione will fail to spell the word

for i, rune in enumerate(runes):
    rune = rune.upper()  # Ignore case
    collected.append(rune)
    
    can_spell = True
    for letter in target_letters:
        if collected.count(letter) < target_letters.count(letter):
            can_spell = False
            break
    
    if can_spell:
        found_step = i
        break

if found_step != -1:
    print(f"Hermione can spell the word '{target_word}' at step {found_step + 1}.")
    print(f"Runes collected until now: {collected[:found_step + 1]}")
else:
    print(f"Hermione cannot spell the word '{target_word}' with the given runes.")
    print(f"Runes collected: {collected}")
