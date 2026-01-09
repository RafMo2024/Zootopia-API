import json

def load_data(file_path):
    """Loads a JSON file."""
    with open(file_path, "r", encoding="utf-8") as handle:
        return json.load(handle)

def serialize_animal(animal):
    """
    Serializes a single animal object to an HTML list item.
    """
    output = ''
    output += '<li class="cards__item">\n'

    # 1. Animal Name
    name = animal.get("name", "Unknown Animal")
    output += f'  <div class="card__title">{name}</div>\n'

    # 2. Animal Details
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

def main():
    """
    Main function to generate the HTML file from JSON data.
    """
    # 1. Load animal data
    animals_data = load_data('animals_data.json')

    # 2. Generate HTML string for all animals
    output = ""
    for animal in animals_data:
        output += serialize_animal(animal)

    # 3. Read the HTML template
    try:
        with open('animals_template.html', 'r', encoding="utf-8") as file:
            template_content = file.read()
    except FileNotFoundError:
        print("Error: The file 'animals_template.html' was not found.")
        return

    # 4. Replace the placeholder
    # Using __REPLACE_ANIMALS_INFO__ to ensure underscores are removed
    new_html_content = template_content.replace('__REPLACE_ANIMALS_INFO__', output)

    # 5. Write the new HTML file
    with open('animals.html', 'w', encoding="utf-8") as file:
        file.write(new_html_content)
        
    print("Successfully generated animals.html.")

if __name__ == "__main__":
    main()