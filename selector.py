import random
class PokemonSelector:
    def __init__(self,api_client: PokeAPIClient):
        self.api_client = api_client

    def _evaluate_conditions(self,pokemon_name):
        """
        Evaluates if a pokemon meets one of the criteria:
        Condition 1: Basic Pokemon (that can evolve).
        Condition 2: Stage 1 Pokemon with no further evolutions.
        """

        try: 
            # Get species data to find the evolution chain URL
            species_data = self.api_client.get_species(pokemon_name)
            evo_chain_url = species_data["evolution_chain"]["url"]
            
            # Fetch the complete evolution chain
            evolution_data = self.api_client.get_evolution_chain(evo_chain_url)
            chain = evolution_data["chain"]

            # Identify the basic Pokemon (root node) and its direct evolutions (Stage 1)
            basic_name = chain["species"]["name"]
            stage_1_evolutions = chain["evolves_to"]

            # Condition 1: Basic Pokemon that can evolve
            if pokemon_name == basic_name and len(stage_1_evolutions) > 0:
                return True
            
            # Condition 2: Stage 1 Pokemon with no further evolutions
            for stage_1 in stage_1_evolutions:
                if pokemon_name == stage_1["species"]["name"]:
                    if len(stage_1["evolves_to"]) == 0:
                        return True
            return False
        except Exception:
            return False
    
    def get_valid_options(self):
        """Searches and returns a list of 4 Pokemon that meet the criteria. """
        
        print("Searching for 4 Pokemon that meet the criteria...")

        # Get a list of the first 151 Pokemon to speed up the process
        response = self.api_client.get_pokemon_list()
        all_pokemon = response["results"]

        # Shufle the list to get random results every time
        random.shuffle(all_pokemon)

        options = []
        for pokemon in all_pokemon:
            name = pokemon["name"]

            # If the Pokemon meets the criteria, add it to the options list
            if self._evaluate_conditions(name):
                options.append(name.capitalize())
            
            # Stop searching once we have found 4 valid options
            if len(options) == 4:
                break
        
        return options
    
    def display_menu(self,options):
        """Displays the menu options and captures de user input."""
        print("Select a pokemon:")
        for i in range(len(options)):
            print(f"{i+1}. {options[i]}")
        
        while True:
            try:
                choice = int(input("\n Enter your choice (1-4): "))
                if 1 <= choice <= 4:
                    return options[choice-1].lower()
                else:
                    print("Please, choose a number between 1 and 4.")
            except ValueError:
                print("Invalid input. Please enter a number")
        