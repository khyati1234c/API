import requests

def fetch_random_joke(show_json=False):
    """
    Fetch a random joke from the Official Joke API.
    
    Args:
        show_json (bool): If True, print the full JSON response.
    
    Returns:
        tuple: (setup, punchline) if successful, else (None, None).
    """
    url = "https://official-joke-api.appspot.com/random_joke"
    
    try:
        response = requests.get(url, timeout=10)  # timeout to avoid hanging
        response.raise_for_status()  # raises HTTPError for bad status codes
        
        joke_data = response.json()
        
        if show_json:
            print(f"Raw JSON: {joke_data}")
        
        return joke_data['setup'], joke_data['punchline']
    
    except requests.exceptions.RequestException as e:
        print(f"Network/API error: {e}")
        return None, None
    except (KeyError, ValueError) as e:
        print(f"Error parsing joke data: {e}")
        return None, None

def main():
    print("Welcome to the Random Joke Generator!")
    
    while True:
        cmd = input("\nPress Enter for a joke, 'j' to see raw JSON once, or 'q' to quit: ").strip().lower()
        
        if cmd in ('q', 'exit'):
            print("Goodbye!")
            break
        
        show_json = (cmd == 'j')
        setup, punchline = fetch_random_joke(show_json=show_json)
        
        if setup and punchline:
            print(f"\n{setup} - {punchline}")
        else:
            print("Could not fetch a joke. Please try again.")

if __name__ == "__main__":
    main()
