# lazaward

Colour palettes from historic sites and objects of the Middle East and North Africa, for Python.

Every palette comes from one photograph: the tiles of the Blue Mosque in Cairo, the painted walls of a tomb at Deir el-Medina, a mosaic in the Bardo in Tunis, the mud brick of Al Jahili Fort. The colours were extracted from the image and then adjusted by hand so they work on a chart.

![All palettes](https://raw.githubusercontent.com/Exhibo-art/lazaward/main/man/figures/palettes.png)

## Install

```bash
pip install lazaward              # colours only, no dependencies
pip install "lazaward[matplotlib]"
```

## Use

```python
import lazaward as lz

lz.get("aqsunqur")                          # all colours, in contrast order
lz.get("nubian", 4)                         # the four most distinct
lz.get("malwiya", 100, kind="continuous")

import matplotlib.pyplot as plt
plt.imshow(data, cmap=lz.cmap("malwiya"))
plt.bar(x, y, color=lz.get("nubian", len(x)))

lz.register()                               # adds lz_<name> and lz_<name>_d to matplotlib
lz.info(kind="categorical", cvd_safe=True)
```

Discrete colours come in contrast order, so the first few are always the most distinct from each other. Each palette is tagged for what it does best: `categorical` for groups, `sequential` for gradients, `both` for either. `cvd_safe` is `True` when the first five discrete colours stay apart under simulated deuteranopia, protanopia and tritanopia.

The same palettes are available for R: [Exhibo-art/lazaward](https://github.com/Exhibo-art/lazaward).

## Palettes

Each source links to its page on [Exhibo](https://exhibo.art), a global art and culture platform.

| Palette | Best for | CVD-safe | Source |
|---|---|---|---|
| `aqsunqur` | both | yes | [Mosque of Aqsunqur (the Blue Mosque), Cairo](https://exhibo.art/places/cairo/blue-mosque-mosque-of-aqsunqur): blue tilework |
| `qalawun` | categorical | yes | [Mausoleum of Sultan Qalawun, Cairo](https://exhibo.art/places/cairo/qalawun-complex): marble, stucco and painted wood of the mausoleum |
| `ibn_tulun` | categorical | yes | [Mosque of Ibn Tulun, Cairo](https://exhibo.art/places/cairo/mosque-of-ibn-tulun): courtyard stone, stucco and sky |
| `meresankh` | both | yes | [Tomb of Queen Meresankh III, Giza](https://exhibo.art/places/cairo/tomb-of-queen-meresankh-iii): painted walls of the tomb chapel |
| `dendera` | both | yes | [Temple of Hathor, Dendera](https://exhibo.art/places/qena/dendera-temple-complex-temple-of-hathor): painted ceiling |
| `red_monastery` | categorical | yes | [Red Monastery, Sohag](https://exhibo.art/places/sohag/red-monastery-deir-anba-bishoy): painted north apse of the church |
| `lustre` | categorical | yes | [Lustre bowl from Fustat, Old Cairo (Cleveland Museum of Art, 1944.476)](https://exhibo.art/museums/cairo/museum-of-islamic-art-cairo): lustre glaze on a Fatimid bowl |
| `khazneh` | categorical | yes | [Al-Khazneh, Petra](https://exhibo.art/places/petra/al-khazneh): carved sandstone facade |
| `wadi_rum` | categorical | yes | [Wadi Rum](https://exhibo.art/places/wadi-rum/wadi-rum-protected-area): sand, rock and sky |
| `qusayr_amra` | both | yes | [Qusayr Amra](https://exhibo.art/places/amman/qusayr-amra): wall paintings of the audience hall |
| `sidi_bou_said` | categorical | yes | [Sidi Bou Said, Tunis](https://exhibo.art/places/tunis/village-of-sidi-bou-said): painted doors and streets |
| `kairouan` | categorical | yes | [Great Mosque of Kairouan](https://exhibo.art/places/kairouan/great-mosque-of-kairouan): lustre tiles and marble of the mihrab |
| `bardo` | categorical | yes | [Bardo National Museum, Tunis](https://exhibo.art/museums/tunis/bardo-national-museum): mosaic of the days of the week and the zodiac |
| `majorelle_blue` | both | yes | [Jardin Majorelle, Marrakech](https://exhibo.art/places/marrakech/villa-oasis-jardin-majorelle): painted villa and garden planting |
| `bou_inania` | categorical | yes | [Bou Inania Madrasa, Meknes](https://exhibo.art/places/fes/bou-inania-madrasa-meknes): zellige, carved wood and stucco of the courtyard |
| `tamegroute` | categorical | no | [Green pottery of Tamegroute](https://exhibo.art/places/marrakech/tamegroute-library-and-green-pottery): green glaze and clay |
| `ait_benhaddou` | categorical | yes | [Ksar of Ait Benhaddou](https://exhibo.art/places/marrakech/ksar-ait-benhaddou): earth walls, palms and sky |
| `suleymaniye` | categorical | yes | [Süleymaniye Mosque, Istanbul](https://exhibo.art/places/istanbul/suleymaniye-mosque): prayer hall dome and stained-glass windows |
| `topkapi` | categorical | yes | [Circumcision Room, Topkapi Palace, Istanbul](https://exhibo.art/museums/istanbul/topkapi-palace): tile panels of the room |
| `ayasofya` | both | yes | [Hagia Sophia, Istanbul](https://exhibo.art/places/istanbul/hagia-sophia-ayasofya): Deesis mosaic in the upper gallery |
| `naqsh_e_jahan` | categorical | yes | [Shah Mosque, Naqsh-e Jahan Square, Isfahan](https://exhibo.art/places/isfahan/naqsh-e-jahan-square-meydan-e-emam-isfahan): tilework of the iwan |
| `golestan` | categorical | yes | [Golestan Palace, Tehran](https://exhibo.art/museums/tehran/golestan-palace): painted tiles of the palace walls |
| `malwiya` | both | yes | [Malwiya Minaret, Samarra](https://exhibo.art/places/baghdad/great-mosque-of-samarra-and-the-malwiya-minaret): brick, dust and sky |
| `blue_desert` | both | yes | [Blue Desert by Jean Verame, Sinai](https://exhibo.art/places/saint-catherine/blue-desert-jean-verame): painted boulders and granite |
| `deir_el_medina` | categorical | yes | [Tomb of Sennedjem, Deir el-Medina, Luxor](https://exhibo.art/places/luxor/deir-el-medina-village-of-the-tomb-builders): painted walls of the burial chamber |
| `bagawat` | sequential | n/a | [Chapel of the Exodus, Bagawat, Kharga Oasis](https://exhibo.art/places/kharga/bagawat-necropolis): dome painting, from a facsimile at The Met |
| `shali` | categorical | yes | [Shali, Siwa](https://exhibo.art/places/siwa/shali-fortress): salt-mud walls of the old town |
| `kom_el_shuqafa` | sequential | n/a | [Catacombs of Kom el-Shuqafa, Alexandria](https://exhibo.art/places/alexandria/catacombs-of-kom-el-shuqafa): carved stone and a painted dome from the Tigrane Pasha Street tomb |
| `nubian` | categorical | yes | [Gharb Soheil, Aswan](https://exhibo.art/places/aswan/gharb-soheil-nubian-village): painted house front |
| `essaouira` | categorical | yes | [Essaouira](https://exhibo.art/places/essaouira/medina-of-essaouira): fishing boat and medina walls |
| `chefchaouen` | categorical | yes | [Chefchaouen](https://exhibo.art/museums/tetouan/kasbah-museum-chefchaouen): blue-washed lanes |
| `at_turaif` | categorical | yes | [At-Turaif, Diriyah](https://exhibo.art/places/riyadh/at-turaif-district-diriyah): mud-brick walls and sky |
| `azm_palace` | categorical | yes | [Azm Palace, Damascus](https://exhibo.art/museums/damascus/azm-palace-museum): painted ceiling and striped stone courtyard |
| `al_jahili` | sequential | n/a | [Al Jahili Fort, Al Ain](https://exhibo.art/museums/abu-dhabi/al-jahili-fort): mud-brick walls and palms |
| `pearling_path` | categorical | yes | [Bayt Siyadi, Pearling Path, Muharraq](https://exhibo.art/places/manama/pearling-path-visitor-centre-muharraq): coral-stone house and carved wood |
| `al_koot` | categorical | yes | [Al Koot Fort, Doha](https://exhibo.art/places/doha/al-koot-fort): whitewash, wood and sky |

## Image credits

The photographs are from Wikimedia Commons and The Cleveland Museum of Art open access collection. Authors and licences are listed in [`CREDITS.csv`](src/lazaward/CREDITS.csv) and returned by `lazaward.credits()`. The package ships colour values only, not the images.

## The name

*Lāzaward* is the Arabic word for lapis lazuli, from Persian *lājward*. The same word reached English as *azure* and gave the stone its Latin name.

## Disclaimer

lazaward is an independent project. It is not affiliated with or endorsed by any of the sites, museums, institutions or photographers named here.

## Licence

MIT
