from models import Pokemon

class PokemonService:
    def __init__(self,api_client):
        self.client = api_client
    
    def _extract_damage_relations(self,type_details):
        """Helper method to extract damage relations."""
        damage_from = []
        # Loop to extract the types this Pokemon receives double damage from
        for t in type_details["damage_relations"]["double_damage_from"]:
            damage_from.append(t["name"])

        damage_to = []
        # Loop to extract the types this Pokemon deals double damage to
        for t in type_details["damage_relations"]["double_damage_to"]:
            damage_to.append(t["name"])

        return {"from": damage_from, "to": damage_to}

    def _extract_abilities(self,poke_data):
        """Helper method to extract abilities and effects."""
        abilities_data = []

        # Loop through each ability reference found in the main Pokemon data
        for abil in poke_data["abilities"]:
            name = abil["ability"]["name"]
            url = abil["ability"]["url"]

            # Follow the specific ability URL to get detailed descriptions
            abil_details = self.client._get(url)

            # Look specifically for the English description among all available languages
            effect_text = "No effect available."
            for entry in abil_details.get("effect_entries",[]):
                if entry["language"]["name"] == "en":
                    effect_text = entry["effect"]
                    break
            
            # Store the clean ability data as a dictionary
            abilities_data.append({"name":name,"effect":effect_text})
        
        return abilities_data


    def build_pokemon_entity(self,pokemon_name):
        """Collects all necessary data and returns a mapped Pokemon entity."""
        print(f"Downloading data for {pokemon_name.capitalize()}...")

        # Basic data
        poke_data = self.client.get_pokemon(pokemon_name)

        # Abilities
        abilities_data = self._extract_abilities(poke_data)

        # Extract damage relations
        # Get the URL for the Pokemon's primary type to find its weaknesses and strengths
        type_url = poke_data["types"][0]["type"]["url"]
        type_details = self.client._get(type_url)

        damage_relations = self._extract_damage_relations(type_details)

        # Evolution chain
        # Get the species data to locate the evolution chain URL
        species_data = self.client.get_species(pokemon_name)
        # Fetch the full evolution tree using that URL

        evolution_chain_data = self.client.get_evolution_chain(species_data["evolution_chain"]["url"])
        evolutions = []

        # Recursive function to navigate the nested evolution tree
        def find_evolutions(chain,current_name, found = False):
            # If the current Pokemon was already found higher in the tree, 
            # it means this node is a future evolution (2nd or 3rd stage), so we save it
            if found:
                evolutions.append(chain["species"]["name"])
            
            # Check if the node we are currently evaluating is our selected Pokemon
            if chain["species"]["name"] == current_name:
                found = True

            # Recursively check the next evolution stages
            for next_stage in chain.get("evolves_to",[]):
                find_evolutions(next_stage,current_name,found)
        
        # Start the search from the root of the evolution chain
        find_evolutions(evolution_chain_data["chain"],pokemon_name)

        return Pokemon(poke_data,abilities_data,damage_relations,evolutions)
