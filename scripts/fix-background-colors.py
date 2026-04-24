import json

# Read the JSON file
with open('assets/data.json', 'r') as f:
    data = json.load(f)

# Function to check if a color is cyan/blue (background)
def is_background_color(color):
    r, g, b = color[0], color[1], color[2]
    # Cyan/blue colors have low red, high green and blue
    # Also check for bright blue colors
    is_cyan = r < 0.4 and g > 0.6 and b > 0.7
    is_blue = r < 0.5 and b > 0.7 and g > 0.5
    return is_cyan or is_blue

# Function to check if a color is already white
def is_white(color):
    r, g, b = color[0], color[1], color[2]
    return r > 0.95 and g > 0.95 and b > 0.95

# White color to replace with
white = [1.0, 1.0, 1.0]

# Counter for replaced colors
replaced_count = 0

# Replace cyan/blue colors with white
if 'color' in data:
    for i, color in enumerate(data['color']):
        if not is_white(color) and is_background_color(color):
            data['color'][i] = white
            replaced_count += 1

print(f"[v0] Replaced {replaced_count} background colors with white")

# Save the modified JSON
with open('assets/data.json', 'w') as f:
    json.dump(data, f)

print("[v0] Successfully updated data.json - background colors are now white")
