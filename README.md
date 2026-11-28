# The World in One Day — 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Kegelapan-ai/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Kegelapan-ai/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

An entry for the [make.fun bounty “Sum up 28 November's world news in one image”](https://make.fun/bounty/news-image-20261128): one program that writes one front page summing up Saturday 28 November 2026.

## The image

`image.png` is a 1024×1024 newspaper front page, drawn deterministically with Pillow by `main.py`. Six stories, all checked against live reporting from 28 November 2026 (AP / Reuters):

1. **Afghanistan — Kunar (lead)** — An explosion at an explosives depot beside a middle school in Asadabad killed 7 students; dozens were injured.
2. **Ukraine — war** — Russia claims its defences downed 1,246 Ukrainian drones overnight (its own claim, unverified); Kyiv offers a Black Sea ceasefire. Kyiv says it shot down most of Russia's 162 drones.
3. **Taiwan — vote** — Voters chose mayors and councils in 22 cities and counties; China sent 33 warplanes and 8 warships around the island.
4. **Australia — Victoria** — Labor loses Victoria after 12 years; Premier Ben Carroll conceded, and Liberal leader Jess Wilson is set to become the state's first popularly elected female premier.
5. **Myanmar — school** — A military airstrike on a village school in Magway Region killed at least 30 people, including an infant and several schoolchildren, opposition and witnesses said.
6. **Kenya — verdict** — Doomsday cult leader Paul Mackenzie was found guilty of the manslaughter of 123 of his followers, who he told to fast to death in Shakahola forest.

The footer adds: Spain votes Sunday in a snap election; Gaza: an Israeli strike killed 2 MSF staff; Germany passed a €556bn budget for 2027. Sources: AP, Reuters, 28 November 2026. Any figure that could not be confirmed against live reporting was left out, and claims are labelled as claims.

## Run it

```sh
python3 main.py   # writes /output/entry.png
```

`main.py` draws the image from scratch with Pillow, so two runs write byte-identical files. No network is used. Python 3.13, standard library plus Pillow.

## Licence

MIT — see [LICENSE](LICENSE).
