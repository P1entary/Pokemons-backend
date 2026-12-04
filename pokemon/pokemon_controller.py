from pokemon.pokemon_schemas import Pokemon
from random import randint, uniform




def attack(this: Pokemon, other: Pokemon) -> bool:
    damage = round((this.attack * (100 / (100 + other.defense))), 2)
    other.current_hp = round(other.current_hp - damage, 2)
    return True




def heal(this: Pokemon) -> bool:
    if this.current_hp == this.max_hp:
        return False
    heal = round(uniform(this.max_hp * 0.1, this.max_hp* 0.5), 2)
    
    this.current_hp = round(min(this.max_hp, this.current_hp + heal), 2)
    return True




def is_alive(this: Pokemon) -> bool:
    return this.current_hp > 0 




def first_to_move(this: Pokemon, other: Pokemon) -> bool:
    if this.speed > other.speed: return 0
    if this.speed < other.speed: return 1
    if this.speed == other.speed: return randint(0, 1)