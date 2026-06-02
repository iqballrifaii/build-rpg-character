def create_character(name, strenght, intelegence, charisma):
    if not isinstance(name, str):
        return 'The character name should be a string'
    if name=='':
        return 'The character should have a name'
    if len(name)>10:
        return 'The character name is too long'
    if ' ' in name:
        return 'The character name should not contain spaces'
    if not all(isinstance(stat, int)for stat in(strenght, intelegence, charisma)):
        return 'All stats should be integers'
    if any(stat < 1 for stat in (strenght, intelegence, charisma)):
        return 'All stats should be no less than 1'
    if any(stat > 4 for stat in (strenght, intelegence, charisma)):
        return 'All stats should be no more than 4'
    if strenght + intelegence + charisma != 7:
        return 'The character should start with 7 points'
    return (
        f"{name}\n"
        f"STR {'●' * strenght}{'○' * (10 - strenght)}\n"
        f"INT {'●' * intelegence}{'○' * (10 - intelegence)}\n"
        f"CHA {'●' * charisma}{'○' * (10 - charisma)}"
    )
print (create_character('Aragorn', 3, 2, 2))