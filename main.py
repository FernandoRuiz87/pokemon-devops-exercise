from api_client import PokeAPIClient,PokeAPIError
from html_generator import generate_pokemon_html
from selector import PokemonSelector
from service import PokemonService

def main():
    # Initialize core dependencies
    client = PokeAPIClient()
    selector = PokemonSelector(client)
    service = PokemonService(client)

    try:
        # Retrieve valid options and display the menu
        options = selector.get_valid_options()

        # Ensure options were found before proceeding
        if not options:
            print("No valid pokemon were found.")
            return

        selected_pokemon = selector.display_menu(options)

        # Follow API URLs to collect detailed data and build the Entity
        pokemon_entity = service.build_pokemon_entity(selected_pokemon)

    except PokeAPIError as e:
        print(f"API Error: {e}")
    except Exception as e:
        print(f"Unexpected error ocurred: {e}")

if __name__ == "__main__":
    main()