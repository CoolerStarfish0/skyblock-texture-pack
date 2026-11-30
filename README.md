# SkyBlock Texture Pack

An original, vanilla-inspired Hypixel SkyBlock texture-art project focused on crisp 16x concepts, short weapon silhouettes, and animated visual effects.

## Download website

The project website is published with GitHub Pages:

**https://coolerstarfish0.github.io/skyblock-texture-pack/**

The website provides the latest generated **artwork preview ZIP**. This is not yet an installable Minecraft resource pack: current sprites are not mapped to Hypixel item IDs, armour sprites are not wearable armour-layer UV maps, and a verified CIT/item-model implementation and Minecraft 26.2 pack metadata are still pending.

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

## Compatibility and installability

The target is Minecraft 26.2 with Fabric and Sodium. Wearable UV maps are now generated using Minecraft's 64x32 armour-layer atlas layout (8 animated frames per texture). They are still not automatically selected for each SkyBlock set: Sodium is a renderer, not an item-override/CIT loader. SkyBlock-specific item recognition therefore needs a separately supported item-model/CIT implementation. Exact pack metadata and loader requirements will be added only after they are verified for the target Minecraft version.

## Armour catalogue

The named armour registry lives in `data/armor_catalog.json`. The generator creates separate helmet, chestplate, leggings and boots sprites for each registered full set, with a distinct colour palette and animation motif chosen to fit its name. Special one-piece items can be registered with only their actual equipment slot. The registry currently has 74 entries, but is not yet a verified exhaustive list of every current Hypixel armour item.

Run `python tools/generate_textures.py` to generate inventory concepts and `python tools/generate_wearable_armor.py` to generate wearable player-model UV textures. The latter writes `assets/minecraft/textures/models/armor/{set}_layer_1.png` and `{set}_layer_2.png`, with matching animation metadata. GitHub Actions regenerates both and publishes them in the website preview bundle when relevant files change.

## Project status

- [x] Original animated weapon and armour inventory concepts
- [x] Wearable Minecraft armour UV texture generator (64x32 UV frame, animated strips)
- [x] Data-driven armour catalogue and texture generator
- [x] Public project download website and automated preview ZIP publishing
- [ ] Verified exhaustive Hypixel armour/item coverage
- [ ] In-game validation of wearable armour UV textures on player models
- [ ] Verified SkyBlock item matching through a compatible CIT/item-model loader
- [ ] Final Minecraft 26.2 resource-pack metadata and in-game compatibility testing

No Faithful assets are included; the visual direction is an original interpretation of a clean, detailed vanilla-style 16x pack.

## Credits

Original project by CoolerStarfish0. Hypixel and Minecraft are trademarks of their respective owners; this project is unofficial and not affiliated with Hypixel or Mojang.
