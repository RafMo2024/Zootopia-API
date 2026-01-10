import requests

API_KEY = "WAF1ueTzlJqGMi1tSvjW2lFPX5v22Zu0YovxSVAz"

def serialize_animal(animal):
    """
    Serializes a single animal object to an HTML list item.
    """
    output = ''
    output += '<li class="cards__item">\n'

    # Animal Name
    name = animal.get("name", "Unknown Animal")
    output += f'  <div class="card__title">{name}</div>\n'

    # Animal Details
    output += '  <p class="card__text">\n'

    # Load characteristics and location
    characteristics = animal.get("characteristics", {})
    locations = animal.get("locations", [])

    # Add Diet
    if "diet" in characteristics:
        output += f'    <strong>Diet:</strong> {characteristics["diet"]}<br/>\n'

    # Add Location (first one)
    if locations:
        output += f'    <strong>Location:</strong> {locations[0]}<br/>\n'
    
    # Add Type
    if "type" in characteristics:
        output += f'    <strong>Type:</strong> {characteristics["type"]}<br/>\n'

    output += '  </p>\n'
    output += '</li>\n'
    
    return output


def fetch_data(animal_name):

    """
    Fetches data for a specific animal from the API Ninja.
    """
    api_url = 'https://api.api-ninjas.com/v1/animals?name={}'.format(animal_name)
    
    # Send request to the API
    response = requests.get(api_url, headers={'X-Api-Key': API_KEY})
    
    if response.status_code == requests.codes.ok:
        # Return JSON response directly (it's a list of animals)
        return response.json()
    else:
        print(f"Error fetching data: {response.status_code}")
        return []

def main():
    """
    Main function to generate the HTML file from JSON data.
    """
    # Load animal data
    animal_name = input("Enter a name of an animal: ")
    animal_name = animal_name.strip()

    print(f"Fetching data for '{animal_name}' from the API...")
    animals_data = fetch_data(animal_name)

    if not animals_data:
        print("No animals found!")
        output = f'<h2>The animal "{animal_name}" does not exist.</h2>'
    else:
        output = ""
        for animal in animals_data:
            output += serialize_animal(animal)

    # Read the HTML template
    try:
        with open('animals_template.html', 'r', encoding="utf-8") as file:
            template_content = file.read()
    except FileNotFoundError:
        print("Error: The file 'animals_template.html' was not found.")
        return

    # Replace the placeholder
    # Using __REPLACE_ANIMALS_INFO__ to ensure underscores are removed
    new_html_content = template_content.replace('__REPLACE_ANIMALS_INFO__', output)

    # Write the new HTML file
    with open('animals.html', 'w', encoding="utf-8") as file:
        file.write(new_html_content)
        
    print(f"Successfully generated animals.html for '{animal_name}'.")

if __name__ == "__main__":
    main()