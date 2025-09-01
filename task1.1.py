from itertools import combinations  # for creating possile squads(all)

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

team_size = 3

all_pokemon = list(pokedex.keys())  
all_teams = list(combinations(all_pokemon, team_size))  # all possible squads

max_types = 0  # track max types covered
best_teams = []  # store strongest squads

for team in all_teams:
    team_types = []  # unique types in this squad
    for pkmn in team:
        for t in pokedex[pkmn]:
            if t not in team_types:
                team_types.append(t)
    
    
    if len(team_types) > max_types: # checking if this team is better than previous
        max_types = len(team_types)
        best_teams = [(team, team_types)]
    elif len(team_types) == max_types:
        best_teams.append((team, team_types))

print(f"Strongest squads of size {team_size} covering {max_types} types:")
for team, types in best_teams:
    print(f"- {team} -> {types}")
