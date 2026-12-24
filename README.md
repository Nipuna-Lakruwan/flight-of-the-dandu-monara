# Flight of the Dandu Monara · දඬු මොනරය

**[▶ Play in your browser](https://nipuna-lakruwan.github.io/flight-of-the-dandu-monara/)**

[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Content: CC BY-SA 4.0](https://img.shields.io/badge/content-CC%20BY--SA%204.0-lightgrey.svg)](LICENSE-CONTENT.md)
[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Code of Conduct](https://img.shields.io/badge/code%20of%20conduct-Contributor%20Covenant-ff69b4.svg)](CODE_OF_CONDUCT.md)

A calm 3D flying game that runs in a web browser. You fly the Dandu Monara, the wooden peacock of Sri Lankan legend, over a map of the island made from real height data.

A storm has torn out the peacock's tail. Its eleven feathers came down across Lanka, each one where an old story lives. Find a feather, hear the story, and watch the tail grow back.

![The wooden peacock with its whole tail](docs/hero.jpg)

There are no downloaded models, textures or sound files. The peacock, the places, the painted sky and the music are all made by the code when the game starts.

## Play

Open **https://nipuna-lakruwan.github.io/flight-of-the-dandu-monara/** in Chrome, Edge, Firefox or Safari.

To run it on your own computer:

1. Download or clone this repository.
2. Open a terminal in the folder and run `python -m http.server 8000`.
3. Open `http://localhost:8000`.

You need a browser with WebGL 2, and an internet connection for three.js and the fonts.

### Controls

| Action | Keyboard and mouse | Phone |
|---|---|---|
| Steer | W A S D, arrow keys, or drag with the mouse | Drag anywhere |
| Beat the wings (go faster) | Hold Space or Shift | Hold the gold button |
| Let the machine fly itself | F | Let it fly button |
| Map | M | Map icon |
| Book of stories | B | Book icon |
| Pause | P or Escape | Pause icon |

W climbs and S dives. You can swap them in the pause menu, where you can also change the graphics and sound. You cannot crash or lose, and your progress is saved in your browser.

## The eleven places

Visit the first ten in any order. Follow the golden thread, or choose a place on the map. Sri Pada opens last.

### Lakegala

![The three-sided rock of Lakegala](docs/lakegala.jpg)

Fly through the lotus rings to the peak where, villagers say, King Ravana took off.

### Sigiriya

![Sigiriya rock](docs/sigiriya.jpg)

Climb around the rock, ring by ring.

### Anuradhapura

![The stupa wrapped in white cloth](docs/anuradhapura.jpg)

Circle the unfinished stupa three times, clockwise, as pilgrims do. White cloth winds over it as you go.

### Rama's bridge

![Shoals in the sea near Mannar](docs/mannar.jpg)

Skim low over the shoals between the island and India.

### Jaffna

![Rings over palmyra palms](docs/jaffna.jpg)

Every ring is a note of a harp tune. Fly the whole tune.

### Trincomalee

![The cleft in Swami Rock](docs/trincomalee.jpg)

Fly through Ravana's cleft in the cliff.

### Batticaloa

![Glowing ripples on the lagoon at night](docs/batticaloa.jpg)

Fly low at night and follow the ripples that sing.

### Kandy

![Kandy lake and the procession](docs/kandy.jpg)

Light the lamps for the elephants of the Esala Perahera.

### Ella

![The nine-arch bridge](docs/ella.jpg)

Thread the arches of the railway bridge.

### Rumassala

![Rumassala hill and Galle fort](docs/galle.jpg)

Catch the healing herbs before they land.

### Sri Pada

![The shadow of Sri Pada on the mist](docs/sripada.jpg)

Rise with the butterflies, reach the summit at sunrise, and see the mountain's shadow fall across the mist.

There are also 16 small sights to come across, such as the Lotus Tower, the stilt fishermen of Weligama and the lakes of Wilpattu.

## What is real?

Every story in the game carries a label: folk tale, legend, epic, chronicle, living tradition or unsolved.

| Real, or really told | Changed or invented |
|---|---|
| The shape of the island, its hills and its main rivers and lakes | Heights are stretched about four times so the hills can be seen from the air |
| The positions of the eleven places and the small sights | Buildings and rocks are drawn far larger than life. Lakegala and Sri Pada are sharpened |
| The legends and chronicles, retold in short new words | The storm, the lost feathers and the child who flies the machine |
| Ravana's flying machine, and the tale of a carpenter who built one for his child | The lamps, the falling herbs and the harp tune |

The stories have not been reviewed by a historian. Corrections are very welcome.

## How it works

### The map

<img src="docs/map.jpg" alt="The painted map of Sri Lanka used in the game" width="300">

`_src/map.py` turns open elevation data into one small picture with one pixel for every half kilometre. It also works out the rivers by sending water downhill and counting how much passes through each cell. The picture is stored inside `map.js`.

The land is drawn in tiles, with fine detail near you and less detail far away.

### The look

The game is meant to feel like a batik cloth that you can fly over. The land shader adds dye washes, wax cracks, paddy fields and contour lines. The sea has wax-line waves, the sun has painted rays, and the clouds are flat scrolls like those in temple murals.

### Flying

The flight model is simple and forgiving. It runs in fixed steps of 1/90 second, so it plays the same on slow and fast computers. The machine rides up over hills and slides around rocks instead of crashing. The self-flying mode steers with the same controls as a player.

### Time of day

Each place has its own hour. As you come close, the sun moves towards it.

### Speed

The game picks light, medium or high graphics by itself, and you can change this in the pause menu. If the frame rate drops, it lowers the resolution slightly.

### Sound

Wind, wing beats, drone, drums, flute, harp notes and the singing lagoon are synthesised with the Web Audio API.

## Files

| File | What it holds |
|---|---|
| `index.html` | The page, menus and styles |
| `map.js` | The island's heights and rivers, packed as a picture |
| `world.js` | Renderer, land, sea, sky, clouds, plants and town lights |
| `bird.js` | The Dandu Monara: hull, wings, tail and pilot |
| `places.js` | The eleven places, their stories and the small sights |
| `sound.js` | Music and sound effects |
| `game.js` | Flying, challenges, camera, map, book, menus and saving |
| `build.py` | Packs everything into one page |
| `single/index.html` | The packed page, made by `build.py` |
| `_src/` | The elevation tiles and the script that makes `map.js` |
| `docs/` | Screenshots used here |

The files are plain JavaScript and load in the order above. There is nothing to install and no build step while you work: edit a file and reload the page. To refresh the single page version, run:

    python build.py

To make the map again you need Python with NumPy and Pillow:

    python _src/map.py

## Take part

Bug reports, corrections to stories, better Sinhala, Tamil names and code are all welcome.

- [How to contribute](CONTRIBUTING.md)
- [Report a bug, a mistake or an idea](../../issues/new/choose)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Report a security problem privately](SECURITY.md)
- [See what has changed](CHANGELOG.md)

## Licence and credits

- **Code:** [MIT License](LICENSE). You may use, change and share it if you keep the licence notice.
- **Words and screenshots:** [CC BY-SA 4.0](LICENSE-CONTENT.md). You may use, change and share them if you give credit and use the same licence.
- **Elevation data:** open data with its own terms. See [CREDITS.md](CREDITS.md#elevation-data).

Built with [three.js](https://threejs.org/) r160 (MIT License). The sources for the stories, the fonts and the map data are listed in [CREDITS.md](CREDITS.md).

If you like this, try my other game: [Secrets of Sigiriya](https://github.com/Nipuna-Lakruwan/secrets-of-sigiriya).
