class Pokemon:
    def __init__(self, data: dict, abilities_data: list, damage_relations: dict, evolutions: list):
        """Entity class that maps raw API data into attributes."""
        # Basic data
        self.name = data["name"].capitalize()
        
        # Sprite
        self.image_url = data["sprites"]["other"]["official-artwork"]["front_default"]
        
        # Stats
        self.hp = self._get_stat(data,"hp")
        self.attack = self._get_stat(data,"attack")
        self.defense = self._get_stat(data,"defense")
        self.base_experience = data.get("base_experience",0)

        # Types
        self.types = []
        for type_info in data["types"]:
            type_name = type_info["type"]["name"]
            self.types.append(type_name)

        # Complementary data
        self.abilities = abilities_data
        self.double_damage_from = damage_relations["from"]
        self.double_damage_to = damage_relations["to"]
        self.evolutions = evolutions


    def _get_stat(self,data,stat_name):
        """Searches for a specific stat within the stats list."""
        for stat in data.get("stats",[]):
            if stat["stat"]["name"] == stat_name:
                return stat["base_stat"]
        return 0
