# pokeClipper
Automates downloading Pokémon fabric patterns hosted on Imgur. It uses Selenium to collect <img> tag URLs from the target page(s), then requests to download each image locally.

## How it works
Collect — A Selenium script opens the Imgur page, scrolls as needed, and extracts direct image URLs from <img> tags.

Save — A download script iterates the URL list and saves files to an output folder.
