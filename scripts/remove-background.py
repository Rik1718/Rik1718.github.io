import json

# Read the JSON file
with open('assets/data.json', 'r') as f:
    data = json.load(f)

def is_green(color):
    """Check if a color is green (stem)"""
    r, g, b = color
    return g > 0.35 and g > r and g > b and r < 0.6

def is_white_or_background(color):
    """Check if a color is white or background (to be removed)"""
    r, g, b = color
    # White colors
    if r > 0.95 and g > 0.95 and b > 0.95:
        return True
    # Cyan/blue background colors (low red, high green and blue)
    if r < 0.4 and g > 0.6 and b > 0.6:
        return True
    return False

# Filter out background pixels
new_coords = []
new_colors = []

for i, (coord, color) in enumerate(zip(data['coordenadas'], data['color'])):
    # Keep only green (stems) and petal colors (not white/background)
    if not is_white_or_background(color):
        new_coords.append(coord)
        new_colors.append(color)

# Update the data
data['coordenadas'] = new_coords
data['color'] = new_colors

# Save the modified JSON
with open('assets/data.json', 'w') as f:
    json.dump(data, f, indent=2)

print(f"Removed {len(data['coordenadas']) - len(new_coords)} background pixels")
print(f"Kept {len(new_coords)} pixels (stems and petals only)")
