class Pokemon():
    id: int
    name: str
    max_hp: float
    current_hp: float
    attack: float
    defense: float
    speed: float
    image_url: str
    abilities: dict

    def __init__(self, data: dict):
        self.id = data['id']
        self.name = data['name']
        self.max_hp = float(data['hp'])
        self.current_hp = float(data['hp'])
        self.attack = float(data['attack'])
        self.defense = float(data['defense'])
        self.speed = float(data['speed'])
        self.image_url = data['image_url']
        self.abilities = data['abilities']
    
    def to_json(self) -> dict:
        data = {
            'id' : self.id,
            'name' : self.name,
            'max_hp' : self.max_hp,
            'current_hp' : self.current_hp,
            'attack' : self.attack,
            'defense' : self.defense,
            'speed' : self.speed,
            'image_url' : self.image_url,
            'abilities' : self.abilities
        }
        return data
