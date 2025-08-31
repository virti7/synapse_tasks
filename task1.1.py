# Step 1: Import combinations (to make squads easily)
from itertools import combinations

# Step 2: Define your Pokédex
pokedex = {
    'Pikachu': ['Electric'],
    'Charizard': ['Fire', 'Flying'],
    'Lapras': ['Water', 'Ice'],
    'Machamp': ['Fighting'],
    'Mewtwo': ['Psychic', 'Fighting'],
    'Hoopa': ['Psychic', 'Ghost', 'Dark'],
    'Lugia': ['Psychic', 'Flying', 'Water'],
    'Squirtle': ['Water'],
    'Gengar': ['Ghost', 'Poison'],
    'Onix': ['Rock', 'Ground']
}

# Step 3: Choose squad size (number of Pokémon in each team)
k = 3  # You can change this to 2, 4, etc.

# Step 4: Make a list of all Pokémon names
pokemon_names = list(pokedex.keys())

# Step 5: Generate all possible squads of size k
all_squads = list(combinations(pokemon_names, k))

# Step 6: Find the strongest squads
max_types_count = 0
strongest_squads = []

for squad in all_squads:
    types_in_squad = []  # This list will store unique types
    
    # Loop through each Pokémon in the squad
    for pokemon in squad:
        # Loop through each type of that Pokémon
        for t in pokedex[pokemon]:
            if t not in types_in_squad:  # Only add if not already there
                types_in_squad.append(t)
    
    # Check if this squad is stronger than previous squads
    if len(types_in_squad) > max_types_count:
        max_types_count = len(types_in_squad)
        strongest_squads = [(squad, types_in_squad)]
    elif len(types_in_squad) == max_types_count:
        strongest_squads.append((squad, types_in_squad))

# Step 7: Print the results
print(f"Strongest squads of size {k} covering {max_types_count} types:")
for squad, types in strongest_squads:
    print(f"- {squad} -> {types}")
