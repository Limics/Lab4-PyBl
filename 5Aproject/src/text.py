import re

# List of place names
places = [
    "阿坝州汶川特别旅游区",
    "南充市阆中古城旅游景区",
    "广安市邓小平故里旅游区"
]

# Regular expression pattern to match the prefix ending with "市" or "州"
pattern = r"^[\u4e00-\u9fa5]+[市州]"

# Remove the prefix from each place name
cleaned_places = [re.sub(pattern, "", place) for place in places]

# Print the results
for place in cleaned_places:
    print(place)
