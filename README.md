# SkyBlock Texture Pack

An original, vanilla-inspired Hypixel SkyBlock resource pack focused on crisp 16x item art, short weapon silhouettes, and animated visual effects.

## Planned art direction

### Weapons
- **Hyperion — Divine Celestial:** ivory and gold blade, heavenly-blue core, celestial gemstone, animated runes.
- **Astraea — Greek Thunder:** ancient gold, lightning-blue accents, Zeus-inspired details.
- **Valkyrie — Holy Fire:** radiant gold-and-white blade with animated flame accents.
- **Atomsplit Katana — Cosmic Deity:** deep-purple galaxy finish, stars, cosmic energy.
- **Scylla — Arcane Magic:** cyan/violet sword blade, crystal detail, midnight-purple grip, arcane runes.

### Armour
- **Crimson — Infernal Warlord:** deep crimson and black, molten accents.
- **Necron — Nether Conqueror:** charcoal and dark red, glowing energy core.
- **Storm — Thunder Sovereign:** electric blue and silver, lightning accents.
- **Aurora — Topographic Ripple:** navy/purple base with cyan, lavender and silver contour lines; the four pieces use distinct patterns and a looping ripple effect.
- **Goldor — Divine Guardian:** ivory and gold heavy plating.

## Compatibility

The target is Minecraft 26.2 with Fabric and Sodium. Sodium is a renderer, not an item-override/CIT loader. SkyBlock-specific item recognition therefore needs a separately supported item-model/CIT implementation. Exact pack metadata and loader requirements will be added only after they are verified for the target Minecraft version.

## Armour catalogue

The named armour registry lives in `data/armor_catalog.json`. The generator creates separate helmet, chestplate, leggings and boots sprites for each registered full set, with a distinct colour palette and animation motif chosen to fit its name (infernal, frost, ocean, mining, dragon, divine, and more). Special one-piece items can be registered with only their actual equipment slot. The registry is being expanded against the in-game catalogue; it should not be treated as a verified exhaustive list until cross-checked against current Hypixel item data.

Run `python tools/generate_textures.py` to generate all registered assets. GitHub Actions also regenerates them when the catalogue or generator changes.

## Project status

This repository is the art and resource-pack source. No Faithful assets are included; the visual direction is an original interpretation of a clean, detailed vanilla-style 16x pack.

## Credits

Original project by CoolerStarfish0. Hypixel and Minecraft are trademarks of their respective owners; this project is unofficial and not affiliated with Hypixel or Mojang.
