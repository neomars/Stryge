# Stryge — night gunship over Paris (playable prototype)

[Français](README.fr.md) · **English**

You are the crew of a fire-support gunship circling at night over a sector of Paris overrun by zombies. Thermal view, three weapons
(25 mm cannon, 40 mm, 105 mm howitzer), civilians barricaded in their buildings: shoot down the infected in the streets, raze an infested
building if you must, and do not lose more civilians than the sector can tolerate. The game is played inside a disc 1,200 m across.

The civilians and zombies are real articulated 3D characters (walking and running with feet planted on the ground, door sieges, feeding,
falling), all different (build, hair, hood, cap, backpack, coat), each tinted differently on screen. Impacts produce explosions with fragments,
sparks, dust and light smoke. The crosshair shows a scale in meters, the caliber, the distance from the laser rangefinder, the time of flight
of shells and what is inside the blast area.

The game has sound: gunfire from the three weapons, the noise of reloading, the humming of the four turboprops in the background, and above
all a **radio** where the control station ("Lutèce"), the aircraft ("Nocturne 2-1") and the gunner exchange, in the language of the game
(French, English, Spanish, Russian or German), the new objectives (direction, distance and number of infected where they appear). The voices are
synthetic and deliberately distorted (encrypted link, cockpit intercom, oxygen mask), with the noises of an aircraft radio. There is **no impact
or collapse sound**: from more than 2,500 m up you cannot hear them.

To bring players back, the game keeps a progression: score, streaks, grades and stars; ranks, support credits and an upgrade workshop; five
campaign sectors and three difficulty levels. After a first victory a **daily challenge** opens (the same scenario for everyone on a given
date, with a local leaderboard and a day streak), as well as an endless **Endless Night**, rule-changing **mutators** that trade a
reward bonus for harder conditions, three **special infected** (colossus, screamer, alpha) and four **supports** called in over the radio
(105 mm barrage, drone, sound decoy, ammo drop).

The game speaks **five languages** (French, English, Spanish, Russian, German), selectable in the game (L key), and **updates itself** from
the GitHub Releases when a newer version is published (G key at the briefing): see "Languages" and "Updating the game".

> **Name.** The game is called **Stryge**, after the chimera of Notre-Dame that overlooks Paris; its working title was
> "Paris Night Gunship". The name was chosen on 26 November 2026: a quick web search found nothing identical, but no trademark,
> domain name or distribution-platform name check was made.

![Night overview: the Latin Quarter, the Seine and the Île de la Cité on the real map (white-hot)](docs/apercu.png)

## What this prototype contains (and does not contain)

| | Status |
|---|---|
| Complete game loop: briefing, 5 to 6 minute mission, victory / defeat, replay | done |
| Thermal view (white-hot / black-hot), noise, bloom, scan lines | done |
| Pylon-turn orbit, steerable gun pod, zoom | done |
| 3 weapons with real ballistics (time of flight, dispersion, fragments, building collapse) | done |
| Articulated 3D characters (13 bones, about 2,600 triangles with accessories): walking and running with feet planted on the ground, twisting pelvis and torso, limping, door siege, feeding, falling, getting back up | done |
| Character variety: build, height, long hair / ponytail / cap / hood, backpack, coat, short sleeves, torn clothes on the zombies | done |
| Civilians and zombies told apart on screen: green / orange tint, upright / hunched silhouette | done |
| Crosshair: scale in meters, caliber, laser rangefinder, time of flight, dispersion, reload, people in the blast area, shells in flight | done |
| Explosions: fireball, shock wave, fragments that bounce and cool, sparks, dust, light smoke, burning ruins | done |
| Zombies on the road network, door sieges, infiltration, civilians fleeing toward evacuation points | done |
| Tactical map, radio log (translated), markers for infested / besieged buildings | done |
| Readable losses: a "N civilians lost" banner with the cause, direction and distance, a detailed counter (buildings, street, shots, razed), a **RAZE: YES / NO** advice under the aim point and on every threatened building, explanations over the radio, details in the debrief | done |
| Knowing what to do now: an **URGENT** banner (what, where, with which weapon), the building to raze shown **red** in the scene, on its frame and on the minimap, crosshair pulled toward the urgent area **in Recruit only**, enlarged in-game text (3 sizes, T key) | done; **never played by a human** (see "Known limits") |
| Play zone halved (a disc of 600 m radius): waves, objectives, evacuations and metro entrances brought inside | done; this is **my reading of "perimeter ÷ 2"**, see "Reduced zone… (lot 8)" |
| Strategic sites (hospital, police station, town hall) whose civilians count double, and an **infection hotspot** (boss): at mid-night one of these sites falls, 50 infected pour out of it and it must be razed before dawn | done; **twelve real sites, at least one per sector** (Latin Quarter 4, Montmartre 2, Les Halles 3, La Défense 2, Stade de France 1), after moving the play disc of Montmartre, La Défense and the Stade; **lot 9 tests passed in continuous integration, never played by a human** (see "Strategic sites… (lot 9)") |
| Recruit: half as many infected in the waves | done (`zombies` key of `data/difficulty.json`) |
| Red square on infected hidden behind a building (Recruit and Veteran), shot guided down to the street | done; **never played by a human** |
| Reload specific to each weapon: switching weapon no longer waits | done |
| Groups of infected coming out of the metro and wandering the streets (five sectors), fewer infected looking for a door | done |
| Street civilians (green) running toward the evacuations and fleeing the infected | done; **never played by a human** |
| Games shorter by 2 minutes, infected of the large waves scattered across their zone, many more street civilians running from the infected, who follow them | done; lot 10 tests (see "Shorter games… (lot 10)"); **never played by a human** |
| Weapon sound: 25 mm burst (real rate of fire, spin-up), 3 variants of the 40 mm, 2 of the 105 mm, 105 mm loading, selector, dry click, aircraft engines in the background | done |
| Spoken radio, in the five languages: exchanges between control station, aircraft and gunner announcing new groups, assaults, forced doors, civilian losses, end of mission (distorted voices, link noise, transmit click) | done; **voices never listened to** (judged on measures), licenses to check before any commercial distribution (see "Sound and radio") |
| Five languages (French, English, Spanish, Russian, German): interface, game data, radio text and voices translated, selectable in the game (L key) and kept in the profile | done; **translations written without a native-speaker reviewer** (see "Languages") |
| Pause: Q key to quit the current game (nothing is saved) | done; tested end to end in the five languages (`quit` scenario); **never played by a human** |
| Updating from the GitHub Releases: check at launch and on demand (G key at the briefing), download verified by SHA-256, installation on click | done; tested without a network, and one real download of the `v1.2.0` `.deb` under Linux; **replacing the `.exe` under Windows and installing under macOS have never been run** (see "Updating the game") |
| Score, streaks (multiplier broken by a blunder), S/A/B/C/D grades, 3 stars per mission, three-page debrief | done |
| Mission objectives announced over the radio (evacuate, hunt, hold a building, intercept a group) and hidden objectives, with markers on the view and the map | done |
| Saved profile: XP, 10 ranks, support credits, a workshop of 26 upgrades (78 levels), 61 medals, cosmetics (13 badges, 7 thermal filters, 6 reticles, 5 radio voices), "Progression" page at the debrief | done |
| Workshop sensors: optics up to ×16, shot predictor, laser designator | done |
| Campaign of 5 sectors (Latin Quarter, Montmartre, Les Halles, La Défense, Stade de France) unlocked by stars, campaign map, 3 difficulty levels (Recruit, Veteran, Nightmare) | done |
| Daily challenge: one scenario per date (sector, city, mutators, waves), identical for everyone, local top-10 leaderboard, day streak | done |
| Endless mode "Endless Night": waves generated on the fly, harder and harder, records per sector | done |
| 6 rule mutators (3 at most at a time) with reward bonus or penalty | done |
| Special infected: colossus (armored), screamer (panics nearby infected), alpha (leads a pack), `special` waves in sectors 2 to 5 | done |
| One-off supports on keys 4 to 7: howitzer barrage, reconnaissance drone, sound decoy, ammo drop | done |
| Flare among the supports | **replaced** by the ammo drop: in thermal imaging, illumination would be useless |
| Replay of the best shot at the debrief | not done |
| Impact and collapse sounds | deliberately absent (too high up to hear them) |
| **Real map of Paris** | **done for five sectors** (Latin Quarter, Montmartre, Les Halles, La Défense, Stade de France), not for the whole inner suburbs; see "Real maps of Paris" |
| Sound listened to and tuned by ear | **not done** (see "Sound", limits) |
| Balance refined by real players | not done |

**The maps are real, but simplified.** The five campaign sectors are cut out of real data: buildings and heights from the IGN BD TOPO,
streets, bridges, parks and the Seine from OpenStreetMap, metro stations. You can recognise the Latin Quarter (Notre-Dame, the Panthéon,
the Luxembourg garden, the Île de la Cité), Montmartre (the Sacré-Cœur, the place du Tertre, Pigalle), Les Halles, La Défense (the Grande
Arche) and the Stade de France with the Saint-Denis canal. The name of the place you fly over is shown under the crosshair and on the
minimap. **What the map is not**: buildings are oriented rectangles (a real outline is approximated by several rectangles) with flat roofs,
**the streets of Saint-Denis and around La Défense are deduced from the gaps between buildings** (the OpenStreetMap extract used only covers
Paris and La Défense) and the number of inhabitants of each building is a game value, not population data. Sources, licenses (ODbL, Licence
Ouverte 2.0) and limits: "Real maps of Paris" further down and `tools/city/README.md`. The generated cities from before ("ParisLite", five
styles) remain available as a fallback.

## Running the game

**Without Godot.** Ready-to-play files (Windows, Ubuntu / Debian, macOS) are published in the repository's
[Releases](https://github.com/neomars/Stryge/releases) (see "Export and build"); the installed game then updates itself from within
(see "Updating the game").

**From the sources.** You need Godot **4.4 or newer** (developed and tested with 4.7.2, "Compatibility" renderer, OpenGL 3.3).

```bash
# from the project folder
godot --path .
```

Or open `project.godot` in the Godot editor, then press F5.

Options (to be placed after `--`):

```bash
godot --path . -- --style=latin --seed=42   # a generated city (styles: latin, montmartre, halles, defense, stade) instead of the real map
godot --path . -- --size=3000          # same, larger (meters); --size or --style replace the sector's real map
godot --path . -- --city=my_city.json  # a city from your own file (pnc-city-1 or pnc-city-2 format)
godot --path . -- --nosound            # no sound at all (also: N key in game)
godot --path . -- --mission=mission_03 # a given sector (even if still locked); default: the last one played
godot --path . -- --difficulty=nightmare   # recruit, veteran or nightmare; default: Recruit until something is won, then the last level played
godot --path . -- --profile=test.json  # another profile file (--noprofile: a fresh profile, never saved)
godot --path . -- --daily              # the daily challenge (--daily=2026-12-25: the one of another date); see "Daily challenge"
godot --path . -- --endless            # Endless Night on the chosen sector (with --mission=… and --difficulty=…)
godot --path . -- --mutators=fog,runners   # starting mutators (fog, radio failure, fragile doors, armored doors, scarce ammo, runners)
godot --path . -- --lang=de            # game language: fr, en, es, ru or de (otherwise the profile's, then the system's, then English); see "Languages"
godot --path . -- --noupdate           # no check for updates (it only happens in an exported game); see "Updating the game"
```

The daily challenge and Endless Night normally open after a first campaign victory; the options above are meant for tests and
screenshots, and do not check this unlock.

Smoothness has only been measured with software rendering, without a graphics card (about 7 to 8 frames per second
in a virtual machine, with the 3D characters and explosions). On a real graphics card it should be much better, but this has not
been measured.

![Civilians (green) and zombies (orange) in close-up, zoom ×8](docs/personnages.png)

![Walk and run cycles and a zombie's gait, side view (test bench tests/viewer.gd)](docs/personnages_cycles.png)

![Character variety: standing civilians, walking civilians, zombies](docs/personnages_variete.png)

![105 mm shell in slow motion on a Seine embankment: fireball, shock wave, sparks, fragments, then a dust cloud](docs/frappe_105mm.png)

![Collapse of an embankment building: dust, fragments, glowing rubble and light smoke, then the named ruins under the crosshair](docs/effondrement.png)

## Controls

| Action | Key |
|---|---|
| Aim the gun pod | mouse, or ZQSD / WASD / arrows (Shift = ×3) |
| Fire | left click (hold for the 25 mm) |
| Weapons | 1, 2, 3 or Tab |
| Supports (at the aim point): 105 mm barrage, drone, sound decoy, ammo drop | 4, 5, 6, 7 (if bought at the workshop) |
| Zoom | mouse wheel (from ×0.25 to ×8, up to ×16 with the workshop optics; the field narrows to 0.45°, 0.23° with maximum optics) |
| Designate an infected with the laser (if the designator is bought) | right click or E; again to release |
| Workshop (briefing and debrief) | A |
| Campaign map (briefing and debrief) | K |
| Mutators (briefing) | U; 1 to 6 turns one on or off (Esc or Enter to go back) |
| Daily challenge and Endless Night (briefing, campaign map and debrief) | J; then D (daily challenge) or N (Endless Night), ← → sector, ↑ ↓ or 1 2 3 difficulty |
| Difficulty (briefing) / on the campaign map | ↑ ↓ / 1 2 3; ← → or Tab to change sector |
| Endless Night: hand the controls back to the crew (score kept) | Esc to pause, then Enter (Q, on the contrary, abandons the game without keeping anything) |
| White-hot / black-hot | Space |
| Civilian / zombie tints (color coding) | C |
| In-game text size: normal, large (default), extra large | T |
| Recenter the orbit on the aim point | R |
| Mute / restore all sound | N |
| Mute / restore the radio voices (keeps the weapons) | V |
| Tactical map | M |
| Help | H |
| Language (briefing and debrief) | L; then 1 to 5 or a click |
| Update the game (briefing) | G |
| Pause | Esc or P |
| Quit the current game (during the pause; nothing is saved, back to the briefing of the same sector) | Q |
| Start / replay | Enter or click |
| Full screen | F11 |

Keys use the physical position: on an AZERTY keyboard, ZQSD works like WASD. The one exception is the **Q** key of the pause: it is the letter Q
engraved on the key, wherever it is (on AZERTY, the one to the left of S), and not the position of the Q of a QWERTY keyboard.

## Languages

The game is translated into **five languages: French (Français), English, Spanish (Español), Russian (Русский) and German (Deutsch)**. Everything
the player reads is translated: menus, briefing, campaign, workshop (upgrades, medals, cosmetics), mutators, supports, help, in-game screen,
radio log, debriefs, as well as numbers, dates and plurals (three forms in Russian). The texts address the player formally
("vous", "usted", "Sie", "вы").

- **Choosing the language.** **L** key at the briefing and at the debrief, or the language button at the top right of these two screens (then 1 to 5, or a click):
  the game rebuilds itself in the chosen language and remembers it in the profile (`settings.lang`).
- **Language on first launch.** The system's if the game knows it, otherwise English. The `--lang=fr|en|es|ru|de` option (after `--`) forces a language
  for one run, ahead of the profile. Tests and the autopilot stay in French, unless `--lang` is given.
- **Radio voices.** The radio speaks the chosen language: each language has its own voice bank (`audio/radio/<code>/voices.wav`, synthetic voices), which says
  the same exchanges as the log displays (bottom left). A change of language reloads the bank; a language without a bank only has the log's text.
  Weapons and the other sounds do not change. See "Sound and radio" for the voices, their settings and their licenses.
- **Quality of the translations.** English, Spanish, Russian and German were written by Claude, without review by native speakers;
  automatic checks verify formats, plurals and missing texts, not the correctness of the language. German and Russian
  (the longest texts) were looked at screen by screen on screenshots, never on a player's machine. **Corrections are welcome.**

**Fixing or adding a translation.** The French text is the translation key: in the code, `Lang.t("Fermer")` returns "Close" in English and
`Lang.n("%d civil perdu", "%d civils perdus", k)` picks the plural form. The tables are the files `data/lang/en.json`, `es.json`, `ru.json` and `de.json`:
`"t"` maps a French text to its translation, `"n"` maps a French singular to the list of its forms (two, three in Russian).
`data/lang/schema.json` names the text keys of the data files (missions, campaign, medals, mutators…), which are translated once at load time.
To fix a sentence, just change its value in the table. To add or change a text of the game, in the code or in the data:

```bash
python3 tools/i18n/sync.py     # adds the new texts to the four tables (empty translation) and removes those that no longer exist
# ... fill in the empty translations of data/lang/en.json, es.json, ru.json and de.json ...
python3 tools/i18n/check.py    # %d / %s formats in the same order, plurals, {c} markers, missing or extra texts; exit code 1 on error
```

`check.py` runs in the GitHub build (the "Essais du jeu" job, i.e. game tests), which also plays, in **each** language, the autopilot's screens and a complete game
(the "Écrans et partie complète en <langue>" jobs, i.e. screens and full game per language). A text without a translation never crashes the game: it stays in French.
To add a sixth language: its code and name in `Lang.CODES` and `Lang.NAMES`, its separators, months and plural rule in `scripts/core/lang.gd`
(`THOUSANDS`, `MONTHS`, `MONTHS_SHORT`, `date`, `plural_index`), its table `data/lang/<code>.json`, `LANGS` and `FORMS` in `tools/i18n/`, `LANG_CODES` in
`scripts/dev/export_check.gd` and the language matrix of the workflow.

## Updating the game

A game installed from a GitHub Release **updates itself from within the game** when a newer version is published:

- **Checking.** At launch (once per run) and on demand, the game reads the latest published Release of the repository (`api.github.com/repos/neomars/Stryge/releases/latest`)
  and compares its serial number with the game's (`v1.3.0`, `V2`, `v1.4.0-beta1`…). Drafts and pre-releases are never offered. If the Release is newer,
  the briefing shows a notice and an "Update" button.
- **The "Update" screen** (**G** key at the briefing, or the button at the top left): installed version, latest published version and its date, a "Check for update" button,
  "Download and install" with a progress bar and cancellation, "View the release page" (GitHub), and the "Check at game launch" box (the profile's `settings.update_check` setting,
  ticked by default).
- **Verified download.** The file for the platform (`.exe` on Windows, `.deb` on Linux, `.dmg` on macOS) is only used after its **SHA-256** fingerprint has been checked, read
  from the API response (`digest` field) or, failing that, from the same Release's `SHA256SUMS.txt`; a file that does not match is deleted. Only
  `https://github.com/neomars/Stryge/releases/download/...` addresses are accepted.
- **Installation, always after a click.** **Windows**: the game downloads the new `.exe` next to itself (if the game folder is write-protected, such as `Program Files`, the file goes to Downloads
  and the game shows it: copy it over the old one), saves the profile, replaces its own file (the old one becomes `.old`, deleted at the next launch;
  rolled back if the replacement fails) then relaunches. **Linux** and **macOS**: the file is saved in the Downloads folder then opened
  (package installer, disk image); the installation is finished by the player. A game in progress is never interrupted: the screen is not reachable in play.
- **Privacy.** The only server contacted is GitHub. It receives the game's version number (`User-Agent: Stryge/<version>` header) and, as with any request on the Internet,
  the machine's IP address. No other data leaves the machine. The check can be turned off in the "Update" screen or with `--noupdate`.
- **When the game never calls GitHub.** From the Godot editor (`godot --path .`), during tests and builds, in `--headless` mode, with `--noprofile`, with the
  autopilot and with `--noupdate`: updating only exists in an exported game with a window. Offline, the launch check fails without showing anything.
- **What this does not guarantee.** The fingerprint protects against a damaged or tampered file in transit, not against a compromised repository: **the files are not signed by a publisher** (neither Authenticode
  nor an Apple developer ID), so Windows and macOS still show their warning for a downloaded file. The game picks the file by its extension
  (`.exe`, `.deb`, `.dmg`): a Release that changes these names or this format breaks the update, which then falls back to the "View the release page" button.

Verified: the lot 11 tests play all the logic without a network (version numbers, parsing of a simulated Release, file choice, fingerprints, replacement of the `.exe` file in a temporary
folder, rollback, messages in each language), the autopilot's `update` scenario shows the screen in each state, and a single manual run, under Linux, read the **real**
API response for `v1.2.0`, downloaded the 32 MB `.deb` and found the same fingerprint as GitHub. **Not verified**: the full path under Windows (replacing the running `.exe` and relaunching) and
under macOS, and a real player's screen: there was no version newer than `v1.2.0` to offer to an exported game.

## Reading the image

- **Civilians**: green tint, upright silhouette. They walk, or run when fleeing toward an evacuation point:
  leaning torso, pumping arms, phases where both feet leave the ground. Face and hands are warmer than the
  clothes, shoes are cold.
- **Zombies**: orange tint, hunched silhouette, outstretched arms, limping gait (some are missing a forearm).
  They trot or run according to their speed, pound on doors, then bend over their victims to devour them.
- **On the ground**: a devoured civilian falls (green tint), then gets back up as a zombie (orange tint) after a few seconds.
  Corpses are cold and untinted.
- The characters are all different: each one's appearance seed sets their build, height, hairstyle,
  backpack, coat and running style. Zombies also get arm posture, a dragging leg,
  torn clothes (warmer skin) and dried blood (colder).
- At the default orbit, a character is only a few pixels tall: the shader enlarges it up to a minimum on-screen size
  (24 pixels, enlargement capped at ×4.2) so that it stays readable. Walking and running are
  clearly visible from zoom ×2 or ×3.
- The **C** key removes the tints if you prefer pure thermal gray. It works in white-hot as in black-hot.
- **Special infected**: a diamond with their name and distance marks them (the colossus adds a health gauge); when the nearest
  one is out of the field of view, an arrow at the edge of the screen shows the direction.
- **Red building**: a building that must be razed ("RAZE: YES" advice) is red in the scene itself, in white-hot as in black-hot,
  with a flashing red frame on its roof and a red square on the minimap. The scene's red has only one other use, thin squares
  (see below): one is a surface, the other an outline.
- **Red square on an infected** (Recruit and Veteran): an infected **hidden behind a building** is surrounded by a thin red square, which disappears as soon as it
  comes into view. A shot at this square is guided down to the street (see "Reduced zone, per-weapon reload, hidden infected, metro and streets").
- **Street civilians**: green civilians come out of the buildings and run toward the evacuation points; they change direction when facing an infected. They
  count in the losses if they are devoured or hit by a shell, but not among the saved.
- **Metro groups**: infected come up from a metro entrance (blue circle "METRO") and wander the streets together.
- **URGENT banner** (top of the screen, center): the thing to do now, where it is and with which weapon (see "Knowing what to do now").
- **Bought supports**: a bar at the bottom of the screen shows, for each key (4 to 7), READY with the number of calls left, the delay
  before the next call, ACTIVE with the seconds left, or DEPLETED.

## Rules

- **Defeat**: too many civilians lost. The threshold (`max_civilians_lost`) depends on the sector and the difficulty (55 in the Latin Quarter
  on Veteran).
- **Victory**: hold until the end of the time (300 s in the Latin Quarter, Montmartre and Les Halles; 330 s at La Défense, 360 s at the Stade de France), or
  "sector secured" when the last wave has passed and not a single infected remains.
- **Play zone**: the game is played inside a disc of 600 m radius (1,200 m across): the aim, waves, evacuations and metro entrances never leave it.
- **Civilians**: they are in the buildings (simple counters) or fleeing toward an evacuation point. A saved civilian is a civilian who reached an evacuation point.
  Many street civilians (90 to 135) additionally run, permanently, toward the evacuation points without counting as saved; they flee the infected, who
  chase them. Devoured or hit by a shell, they count as lost, but for only 30% of a loss (see "Shorter games… (lot 10)").
- **Zombies**: they walk on the streets (some run). About 3 in 10 look for an occupied door and pound on it, the others wander and chase the civilians
  they meet; groups come up from the metro. When the door gives way, they go in. In an infested building, they devour the residents; a devoured civilian gets back up as a zombie a few seconds later.
- **Destroying a building** kills everyone inside, zombies and residents alike. The civilians who remained there count as lost (`collateral_counts_as_lost`, adjustable in `data/mission_01.json`). When to do it: see "Understanding losses and knowing when to raze".
- **Weapons**: the 25 mm is accurate and fast but barely damages buildings; the 40 mm has a medium blast; the 105 mm razes an ordinary building in one shot. Ammunition regenerates slowly. Each weapon has its own reload: switching weapon is instant.
- **Aiming**: a building standing in front of a target hides it, and the shell lands on its roof. You must aim at what you see. Exception, in Recruit and Veteran:
  an infected hidden behind a building is surrounded by a red square, and a shot at this square is guided to it.
- The reticle circle represents the blast radius of the selected weapon (see "Reading the crosshair").

### Understanding losses and knowing when to raze

A civilian is lost in **four ways**. At each loss, a banner at the top of the screen announces "N CIVILIANS LOST" with the cause, the
direction and distance of the place, and what to take from it; the LOSSES counter gives the detail (`BUILDINGS 5 · STREET 2 · SHOTS 1 · RAZED 2`),
the radio explains it and the end-of-mission debrief repeats it.

| Cause | What happened | What to do |
|---|---|---|
| **Devoured in a building** | infected forced the door and are eating the residents | before: shoot down with the 25 mm those pounding on the door; after: the rule below |
| **Devoured in the street** | a resident who was fleeing was caught | shoot down the infected around the infested building and the evacuation points |
| **Killed by your shots** | a shot hit civilians in the street | read the number of civilians in the blast area before firing (see "Reading the crosshair") |
| **Buried under a razed building** | a shell destroyed an inhabited building | only raze if the building is lost |

**When should you raze a building? Only when it is already lost.** Razing kills *all* the residents, and the infected with them: for the
civilians it is never a good deal, it is the way to stop the contagion before it spills into the street. The game does the calculation
for you and shows it in three ways, with a single rule (`BuildingSystem.advice`): **RAZE: YES / NO** in the right-hand column of the
crosshair when it rests on a building, a label on every threatened building (the most urgent first, a single screen-edge arrow
toward the most urgent of the others), and a sentence over the radio ("Building lost. Gunner, you may raze it.").

- **YES**: at least 4 infected inside **and** at most 14 living residents. From 4 infected they pour out, one every
  2.5 s: the building becomes a source of infected that never dries up. Once at YES, the advice stays there as long as there are infected inside (it does not
  go back to NO because one of them just came out and the count dropped to 3). Two other cases: at most 2 residents with 2 infected
  (there is hardly anything left to save), and the overwhelmed building (at least 6 infected and at least a third of the number of residents, for at most 60
  residents).
- **NO, the door holds** (label "DOOR UNDER ATTACK n %"): shoot down the infected in front of the door with the 25 mm. This is when you save the most civilians.
- **NO, hold the street** ("INFESTED ×n · DO NOT RAZE": fewer than 4 infected inside, or too many residents to bury): the residents flee one by
  one; shoot down the infected who come out and those who catch up with the fugitives.
- **NO, no residents left** ("NO RESIDENTS LEFT" under the crosshair): there is nothing left to save, keep your shells.

In the score, **razing a lost building** costs −40 points per civilian, like a devoured civilian, with no blunder and no broken streak; **razing a building that
was still holding** is a blunder (−150 points per civilian, streak broken). In both cases the civilians count toward the loss threshold, but in
Recruit and Veteran those your shells killed only count for 50 or 60% (see "Difficulties").

Where do the thresholds (4 infected, 14 residents) come from? The first is mechanical: with 4 infected inside, they pour out and the building never
empties. The second was chosen with a test robot that applies the same advice as the player; its results prove nothing about a
human and they are **mixed**. A first trial favored razing (over 64 games in Montmartre and Les Halles, in Recruit and Veteran:
44 victories without ever razing, 55 following the advice), but the final trial, on the game as shipped (Veteran, five sectors, 32 games
each), does not favor it: 112 victories with the advice, 122 without ever razing (Latin Quarter 31 against 29, Montmartre 23 against 28,
Les Halles 28 against 29, La Défense 13 against 17, Stade de France 17 against 19; the gap is within the noise of the measurement). **Razing is therefore a
last resort, not a way to win**: the advice mainly serves to avoid doing it wrongly (−150 points and a broken streak) and to stop
the contagion when the building is already lost. The lock (the advice does not go back to NO when the first infected comes out) prevents
the label from flickering between YES and NO while the shell is in the air.

![RAZE: YES advice under the crosshair and labels on threatened buildings](docs/conseil_raser.png)

![Losses banner: lost building razed (−40 per civilian, no blunder)](docs/pertes.png)

![Help (H key): controls and rule for razing a building](docs/aide_raser.png)

![End-of-mission debrief: the civilians lost, cause by cause](docs/bilan_pertes.png)

### Knowing what to do now: URGENT banner, red building, assisted aim

Feedback from 25 November ("it's not clear, you can't tell what is urgent, color a building to be destroyed red, the characters to read are
too small"): the screen showed many labels of the same weight. The game now computes **a single priority at a time**, the thing to do
now (`scripts/sim/priority.gd`, read by the display, by the assisted aim and by the tests), and shows it in four ways.

![Building to raze in red, URGENT banner and enlarged text (Recruit, "large" text)](docs/urgent_immeuble_rouge.png)

**1. The URGENT banner** (top of the screen, center, no wider than half the screen) fits in three lines: *what* ("URGENT · RAZE
THE BUILDING"), *where and with which weapon* ("TO THE NORTH-WEST · 770 M · 105 MM (KEY 3)": direction and distance from the aim point, the key being
shown only if the advised weapon is not the one in hand; or "CROSSHAIR IN THE AREA · FIRE" when the aim is already in the area) and *why*
("LOST · 4 INFECTED INSIDE · 9 RES."). The leading word is URGENT (levels 3 to 5), PRIORITY (level 2) or OBJECTIVE (level 1); with no threat, it is reduced to
"NO EMERGENCY". Loss announcements come below it, never over it.

![Target out of view: banner with direction and distance, large arrow at the screen edge](docs/urgent_hors_champ.png)

**2. A marker on the target.** In view, the targeted building gets a large frame and an infected in the street large corner brackets; out of view, a large
pulsing arrow at the screen edge gives the direction, with the distance. The other labels (threatened buildings, special infected, objectives)
stay smaller and move away from the HUD and banner texts instead of overlapping them.

**3. The building to raze is red.** As soon as the advice turns to "RAZE: YES", the building turns red **in the scene itself** (the thermal
shader tints it: bright red in white-hot, dark red in black-hot), its roof gets a flashing red frame, its vertical edges are
traced and the minimap shows a red square ringed by a pulsing circle. **The scene's red is used for this only**: the other alerts are white, salmon or
amber (orange in black-hot). Since lot 8, thin red squares, not a solid fill, also surround the infected hidden behind a building in Recruit and Veteran
(see "Reduced zone, per-weapon reload, hidden infected, metro and streets"). It goes out as soon as the building no longer needs razing (no more residents, no more infected, collapsed) and comes back if
the building becomes lost again.

![Black-hot: the building to raze stays red](docs/urgent_noir_chaud.png)

**4. The text is larger**: three sizes (normal as before, **large by default**, extra large), **T** key to switch from one to the other;
the choice is kept in the profile. See "Text size" below.

#### What comes first

| Level | Situation | Banner | Advised weapon | Pull |
|---|---|---|---|---|
| 5 | lost building with residents (advice RAZE: YES) | URGENT · RAZE THE BUILDING | 105 mm | 1.0 |
| 4 | infected within 9 m or less of fleeing civilians | URGENT · SHOOT THE INFECTED ("2 CIVILIANS CHASED") | 25 mm | 1.0 |
| 3 | door under attack at 55% or more, or already forced | URGENT · DEFEND THE DOOR, or DOOR FORCED | 25 mm | 1.0 |
| 3 | colossus, screamer or alpha alive | URGENT · SHOOT DOWN THE COLOSSUS, THE SCREAMER or THE ALPHA | 105 mm, 25 mm, 40 mm | 0.8 |
| 2 | infected between 9 and 16 m from civilians | PRIORITY · SHOOT THE INFECTED | 25 mm | 0.7 |
| 2 | door under attack between 12 and 55% | PRIORITY · DEFEND THE DOOR | 25 mm | 1.0 |
| 2 | building infested but not lost | PRIORITY · INFESTED BUILDING ("DO NOT RAZE · HOLD THE STREET") | 25 mm | 0.8 |
| 1 | mission objective in progress | OBJECTIVE · DEFEND THE BUILDING, COVER THE EVACUATION (25 mm) or INTERCEPT THE GROUP (40 mm) | depends on the objective | 0.5 |
| 0 | nothing | NO EMERGENCY | | |

The highest level always wins, whatever the distance; at equal level, it is the target nearest to the aim point. So that the banner
and the crosshair do not jump from one target to another, a priority in place is kept for at least 3 s; another of the same level only replaces it afterwards
if it is closer to the aim point by more than 400 m, whereas a higher priority, or the disappearance of the target, replaces it immediately.
The calculation is redone at most every 0.25 s of play. The constants are at the top of `scripts/sim/priority.gd` (`PERIOD`, `HOLD_S`, `STICKY_M`,
`DOOR_URGENT`, `STREET_NEAR_M`, `STREET_NOW_M`). **This is a heuristic of this prototype**: it ranks situations in the order in which the game's rules
make them costly, not in the order an expert player would always choose.

![Level 2 priority: door under attack at 14%; direction, distance and weapon in the banner, arrow at the screen edge](docs/urgent_rue.png)

#### The Recruit's assisted aim

In **Recruit only** (`assist`: 1.0 in `data/difficulty.json`; Veteran and Nightmare: 0, the aim obeys only the player there), the gun pod is gently pulled
toward the area of the urgent target (`scripts/core/assist.gd`). It is only a **magnet**:

- it brings the aim to the ground point whose line of sight passes through the target (for a building, through its roof: seen from the gunship, this point is a little
  behind the building, and that is indeed where to aim for the shell to land on the roof) and **stops as soon as the crosshair is in the area**
  (85% of its radius: 10 to 30 m for a building to raze, 20 to 26 m for an infected, a door or a building to defend, 30 m or more for an objective);
  it only resumes if the aim leaves it beyond 125% of the radius. So it does not place the shot for you: **it never fires**;
- speed: at most 180 m/s on the ground, **never more than 0.9 image widths per second** (at high zoom it goes slower so as not to scroll the image
  all at once) and never less than 0.15 image widths per second, multiplied by the "Pull" column of the table above; it slows down on arrival;
- **the player stays in charge**: as long as the mouse or keyboard moves the aim, the magnet keeps only 30% of its strength and it regains full strength
  after 0.5 s of calm; if the player clearly moves away from the target (0.35 s), the magnet suspends itself for 3 s; it is silent while firing and for 0.7 s afterwards,
  and when the laser designator holds an infected;
- it only acts during the current game and starts from zero at each new game.

Measured by the tests (`--lot7`, simulated game, no player): from 752 m from the area of a building to raze, the aim enters it in **5.7 s** at base zoom
(8 m from the aim point for an area of 10 m, then no more movement) and in **10.2 s** at 1° of field (image width of 99 m instead of 394 m);
while the player moves the aim, the pull falls to 30% (54 m in 1 s instead of 180 m).

![Four seconds later, without the player touching the mouse: the aim has gone from 778 m to about 80 m from the area and the red building comes into view](docs/urgent_viseur_attire.png)

#### Text size

`T` cycles through the three sizes of the in-game text (×1.0 as before, **×1.3 by default**, ×1.6); a "TEXT: LARGE" message confirms it
and the choice is saved in the profile (`settings.text`, from 0 to 2). The panels at the top (banner, losses, announcements) are capped at ×1.3 so as not to
eat up the screen and stack under one another, above the crosshair texts; the top branch of the crosshair stops below them. **The menus
(briefing, workshop, campaign map, debrief) keep their previous size**: only the in-game screen, the help (H) and the pause change.

![Same scene at extra-large text (×1.6)](docs/urgent_texte_tres_grand.png)

#### What is verified, and what is not

- **Verified by the tests** (`godot --headless --path . -s tests/sim_test.gd -- --lot7`, 53 checks, 0 failures; full suite: 519 checks,
  0 failures): the choice of priority (each level, the order, the 3 s hold, the cached calculation), the red passed to the renderer and switched off when
  needed, the aim arriving in the area without overshooting or trembling, the speed cap at high zoom, the player taking over, the silence
  while firing, the total absence of assistance in Veteran and Nightmare, the saving and bounds of the text setting, and the call order in `main.gd`.
- **The simulation did not change**: four test-robot games in Recruit at Montmartre (seeds 1914, 1945, 1976 and 2007) give exactly the
  same results with the previous version and with this one. The robot does not go through the magnet (it commands the aim itself): this comparison
  proves the rules did not move, not that the magnet helps.
- **Overlapping texts**: the HUD records the rectangle of each text (`debug_rects`, `report_overlaps()`). The nine witness views of the `urgent`
  scenario show no overlap at the three sizes. A frame-by-frame check, in a deliberately busy scene (three losses stacking up,
  screen-edge arrows, threatened buildings on the path of the aim, 259 frames), finds isolated frames where two texts touch:
  **2 to 4 frames out of 259 at normal text, 2 at the default text, 9 or 10 at extra-large text** (two passes per size, which differ by a few frames;
  they occur when a panel appears, a label moves or the "RAZE" advice is displayed: the layout is set from the previous frame). It is not zero, and at extra-large text, on a
  720-line window, the screen is busier and these cases are more frequent: the "large" text is the one that was tuned with the most care.
- **Not verified**: the effect of the magnet **on a player** (comfort, "gliding" feel, the setting of 180 m/s, 0.9 image widths per second
  and 30%); it was only tried in simulation. The relevance of the order of priorities for a human. The look of the red on anything but the
  Latin Quarter sector's screenshots (the other sectors and the other difficulties were not looked at one by one). Very busy scenes beyond
  the test scenario.

### Reduced zone, per-weapon reload, hidden infected, metro and streets (lot 8)

Feedback from 26 November ("it's better but not enough"): six requests, handled together. The table says what was done and where to tune it;
each point is then detailed, with what was measured and what was not.

| Request | What was done | Where to tune it |
|---|---|---|
| 1. Restrict the perimeter by 2 | the game is played inside a disc of **600 m radius** (1,200 m across instead of 2,400 m on a side); waves, objectives, evacuations and metro entrances are brought inside it | `zone` key of the missions, `tools/city/rezone.py` |
| 2. Red square on "locked" zombies, only behind a building | a thin red square surrounds each infected **hidden by a building** (Recruit and Veteran); a shot at this square is guided down to the street | `lock` key of `data/difficulty.json`, `scripts/core/lock.gd` |
| 3. Switch weapon without waiting for the previous one to reload | each weapon has its own reload, which continues in the background | `scripts/core/arms.gd` |
| 4. Groups of zombies wandering the streets after coming out of the metro | `metro` waves in the five sectors: a group comes up from an entrance in the zone and wanders together | `waves` (type `metro`) of the missions |
| 5. Fewer zombies trying to get into the buildings | only 3 infected out of 10 look for a door; the others wander the streets | `rules.seek_ratio` |
| 6. More (green) civilians running in the streets and afraid of the zombies | 90 to 135 street civilians at all times since lot 10 (30 to 45 before): they come out of the buildings, run to an evacuation point and flee the infected, who chase them | `rules.amb_*` |

#### 1. The play zone: a disc of 600 m radius

Before, the full 2,400 m × 2,400 m of the map was playable. Now the `zone` key of each mission (`cx`, `cz`, `radius_m`) limits the game to a
**disc of 600 m radius** around a center chosen per sector (`ZONE_CENTER` in `tools/city/rezone.py`): the center of the map in the Latin Quarter and Les Halles; shifted by 130 to 205 m in Montmartre, La Défense
and the Stade de France, so that the disc contains strategic sites (see "Strategic sites… (lot 9)").
What depends on it:

- **the aim** stays inside the disc (it is held at the edge); the scenery around is still drawn, but empty;
- **waves and objectives** appear only inside it, with radii halved (`r_min`, `r_max`, `radius`, `max_evac`);
- **the 9 evacuation points** (a 3 × 3 grid tightened around the center) and **8 metro entrances** are inside the disc: `tools/city/rezone.py` moves
  them (see "Real maps of Paris");
- **the minimap** only shows the disc, with a 40 m margin;
- **the orbit does not change** (radius 800 to 1,200 m, altitude, speed): the gunship circles at least 200 m from the edge of the disc and the image keeps
  its previous geometry;
- a mission without a `zone` key is played on the whole map, as before (work missions, old files).

**How "restrict the perimeter by 2" was understood.** I halved the **dimension** of the zone (diameter of 1,200 m instead of
2,400 m), which divides its **area** by more than five (1.13 km² instead of 5.76 km²). If the idea was to divide the area or the perimeter by
two, the disc should be wider (radius of about 960 m for the area, 760 m for the perimeter of the old square): then change
`radius_m` in the five missions **and** `ZONE_R` in `tools/city/rezone.py`, rerun this script and adapt the check of `_lot8_data` in
`tests/sim_test.gd`, which expects 600 m.

#### 2. Reload is specific to each weapon

Before, the rate of fire was that of the weapon in hand: you left the howitzer that had just fired and the new weapon waited for its 6 s. Now each
weapon has **its own timer** (`Arms.cooldowns`): switching weapon (1, 2, 3 or Tab) creates no delay and touches no timer. A weapon you
have just left **finishes reloading in the background**: after a 105 mm shot, switching to the 25 mm or 40 mm is instant, and the 105 mm is ready 6 s
after its shot, whether you hold it or not. Going back to the 105 mm before its 6 s are over does not make it ready sooner: it is the same howitzer. In the weapon
list (bottom left), a bar under each weapon that is reloading (40 mm and 105 mm) fills up to READY, even for those you are not holding;
the red arc around the reticle always follows the weapon in hand.

![Per-weapon reload: the 25 mm fires, the bar under the 105 mm shows its reload continuing in the background](docs/lot8_rechargement.png)

#### 3. Red squares: the infected hidden behind a building

Seen from the gunship, a building hides the street behind it: you see infected disappear, and a shell fired at that spot lands on the roof.
The game therefore keeps an eye on them (`scripts/core/lock.gd`):

- **a thin red square** surrounds each living infected whose line of sight is cut by a building (same test as for the aim:
  `BuildingSystem.blocked`). **An infected in view has no square**, and the square disappears as soon as it comes into view. A corpse has none. The measurement is smoothed
  (2 measurements out of 3) so that the square does not flicker. The side is 3.2 m on the ground, bounded between 16 and 52 px at normal text; at most 90 squares, those nearest
  to the aim first; a square that would land on a HUD text or on another square is skipped;
- **a shot at the square is guided**: if the aim ray hits a building but passes, on the ground, within the weapon's blast radius (3.2 m for the 25 mm,
  8 m for the 40 mm, 22 m for the 105 mm) of a locked infected, the shell does not burst on the roof: it lands in the street at that spot, as if it had been fired
  at an infected in the open. It is a **game abstraction**, not ballistics: it is what gives meaning to the word "locked" (aiming at the square is enough);
- **the building to raze keeps its shells**: the "RAZE: YES" red (tinted solid fill in the scene, flashing frame, square on the minimap) remains the
  sign of a lost building, and a shot at that building is never deflected. The two reds are not confused: one is a surface, the other thin
  squares around silhouettes;
- **per difficulty** (`lock` in `data/difficulty.json`): 1 in Recruit and Veteran, 0 in Nightmare (no square and no guided shell);
- **cost**: the calculation is spread out (at most 16 infected evaluated per frame, one pass every 0.15 s, at most 120 infected, the nearest to the
  aim). Measured in the tests, without display: 0.9 ms per frame on average and 2.8 ms at worst with 120 candidates.

![Red squares around the infected hidden behind buildings (Latin Quarter, Recruit, white-hot)](docs/lot8_carres_rouges.png)

![Same scene in black-hot](docs/lot8_carres_noir_chaud.png)

![40 mm shell fired at the roof above the hidden infected: the crosshair announces "GUIDED SHOT" (in place of the building and the "raze" advice), the shell will land in the street](docs/lot8_tir_guide.png)

#### 4. Groups coming out of the metro

Each sector now has `metro` waves (3 to 8 per sector, depending on its duration): a group of 3 to 9 infected (before the effect of the difficulty) comes up
from one of the 8 metro entrances of the zone, chosen between `r_min` and `r_max` from the orbit center and more than 80 m from the aim. The radio announces it
("a group of infected is coming up from the metro"), smoke marks the entrance, and the entrance is marked by a blue "METRO" circle on the view and on the tactical
map. The group **wanders together**: all its members share the same goal for 40 s, then another; they **do not attack doors** but
chase the civilians they meet (see 6). Which entrances are which? In Les Halles, all 8 are real stations (Sentier, Réaumur-Sébastopol, Étienne
Marcel, Bourse, Les Halles); in the Latin Quarter, 4 out of 8 (Saint-Michel and Cité); in Montmartre, 2 out of 8 (Anvers); at La Défense, 2 out of 8 (the Grande Arche);
at the Stade de France none (the station is on RER B, which the data used does not cover). The others are simple intersections, which the game treats
the same way: **these are game landmarks, not a metro map**.

![Nine infected come out of a metro entrance and wander together (Latin Quarter, Recruit)](docs/lot8_groupe_metro.png)

#### 5. Fewer infected storming the buildings

Before, every infected in the street looked for an occupied door. Now **only 3 in 10** do (`rules.seek_ratio` = 0.3; without this rule, 1.0 as
before): the others **wander** the streets and only go after civilians passing within reach. Assaults, breaches and groups marked with an
"intercept" objective still target a door (that is their purpose). Measured in a simulated game: 32% of the street infected look for a door.
Civilians who get back up after being devoured also have their role drawn at random.

#### 6. Civilians in the streets

In addition to the residents fleeing an overrun building, **90 to 135 street civilians** (`rules.amb_target`, depending on the sector; 30 to 45 before lot 10) are present at all times.
A civilian comes out of the door of an inhabited building in the zone (intact, more than 60 m from an infected) every 0.5 s (1.6 s before lot 10) as long as the desired number is not reached
(`amb_spawn_s`), **runs** to an evacuation point and disappears on arrival. If it sees an infected within 60 m (`amb_fear_m`, 45 m before), it **changes course**
and heads for the exit that takes it furthest from it; if cornered, it flees the opposite way then hides. A free infected that sees a civilian within 60 m
(`amb_chase_m`, 28 m before) chases it, then follows it: see "Shorter games, scattered infected, streets full of fleeing civilians (lot 10)". What this changes for you:

- **they count**: a street civilian who is devoured is a "devoured in the street" loss (defeat threshold, banner, debrief); a civilian killed by a shell is a
  "killed by your shots" loss, with the difficulty's weight (50% in Recruit, 60% in Veteran). Since lot 10, each one only weighs **30% of a loss** in the threshold and in the score
  (`amb_lost_weight`), but is still counted in full among the dead and breaks the streak; the URGENT banner's "infected within 9 m or less of civilians" rule
  and the civilian count of the crosshair's area take them into account;
- **they earn nothing**: reaching an evacuation point adds them neither to the saved, nor to the score, nor to the evacuation objectives (they leave the zone
  silently); otherwise, letting the game produce them would be enough to earn stars. They serve as a **reason to shoot accurately** and as bait for the infected.

![Street civilians (green) running, an infected (orange) on their heels, a red square on a hidden infected and, at the bottom, the group that came out of the metro (Latin Quarter, Recruit, 610 m field)](docs/lot8_civils_rues.png)

#### What is verified, and what is not (lot 8)

- **Verified by the tests** (`godot --headless --path . -s tests/sim_test.gd -- --lot8`, 61 checks, 0 failures; full suite: 581
  checks, 0 failures): the data of the five missions (zone, orbit outside the disc, waves and objectives inside the zone, metro groups, crowd rules);
  per-weapon reload (no delay on switching, background reload, the howitzer not ready sooner); the zone (aim held, appearances,
  evacuations and metro inside the disc); the share of door seekers; the metro groups (they walk together, tighter than isolated wanderers, without
  attacking a door); the street civilians (appearance, running, fleeing, leaving without being counted as saved, "street" loss when they are devoured, collateral
  victims); the red squares (hidden or not, corpse, building to raze, Nightmare) and the guidance (a 40 mm shell fired at a hidden infected lands
  in the street and kills it).
- **Measured**: a player who does nothing loses a sector later than before, and the test robot wins much more often (see "Balance"); at
  each entrance, a metro group moves 41 to 44 m away in 30 s (average over the 8 entrances) and stays more bunched than isolated wanderers starting from the same
  point (maximum distance from the group's center: 25 m against 52 m in the Latin Quarter, 36 m against 47 m at La Défense); in 120 s, 47 street civilians reach an
  exit without any being counted as saved or lost; on four captures, in four sectors, a 40 mm shell fired at 5 hidden infected leaves
  0, 0, 1 and 2 standing.
- **HUD text check**: the nine witness views of the `lot8` scenario show no text overlapping another, at the three text sizes
  (0, 1 and 2). But over 259 frames of a busy scene (Latin Quarter, Recruit), the frame-by-frame check finds **13 frames where two texts touch
  at normal text, 1 at the default text and 12 at extra-large text** (one pass on the shipped code; other passes, on other sectors or before the
  last touch-ups, gave 8 at normal text, 1 to 5 at the default text and 16 at extra-large text). It is not zero: it is mostly the reticle text passing over the objective panel (normal text), screen-edge "RAZE" arrows
  that touch each other and the losses banner touching "NO THREAT" (extra-large text), on a few isolated frames.
- **Not verified**: everything that depends on a human player. The comfort of aiming at a red square, the "locking" feel, the readability of the
  squares when there are 30 or 40, the number of street civilians (30 to 45: is it enough for the streets to feel alive?), the behavior of the
  metro groups, the 30% share of door seekers. The look on other sectors and difficulties than those of the captures. The test robot uses
  neither the squares nor the guided shells (it aims itself at what it sees): the balance figures measure the effect of the "zone, door seekers,
  metro, street civilians" whole, without separating the share of each, and **not the help of the red square**.

### Strategic sites, infection hotspot (boss) and Recruit with half as many infected (lot 9)

Three requests, handled together: locate on the maps sensitive places (hospitals, police stations, town halls) that count double because they are
strategic; in Recruit, multiply the number of infected by 0.5; make the night's "boss" one of these places, infected, from which 50 infected pour out
and which must be destroyed. The three interpretation choices are given below: they are mine, to be confirmed.

**Strategic sites** (`data/sensitive.json`, built by `tools/city/sensitive.py`, read by `scripts/sim/sensitive.gd` and `BuildingSystem`).
- Per sector, a list of sites `{id, kind (hospital, police, townhall), name, x, z}`: `x` and `z` are the **center of the map's building** (the fields `w`, `d`,
  `h`, `occ` are only used for checking). `kinds` gives the label and the minimum number of residents (hospital 36, police station 24, town hall 20: an empty hospital would not
  be strategic); `weight` is 2. The file is only read on a **real sector map** (`meta.sector` of the city file): a generated city
  (`--style`, `--size`) has no strategic site.
- **Counts double.** A civilian **devoured** in a strategic site counts for 2 in the loss threshold and is worth twice the price of a devoured civilian in the score;
  civilians **buried** under a razed site also count double (threshold and score); a civilian who **left** a strategic site and reaches the evacuation counts for 2
  saved. The death counts (`Director.eaten`, `dead_by`) keep the true number of civilians. On screen: "−2" and "STRATEGIC SITE ×2" on the loss event.
- **On screen.** The site's name is a landmark (name shown under the crosshair, with its kind and weight: "HÔTEL-DIEU · HOSPITAL ×2"), a **golden ring** marks it on the
  minimap (dull once the site is destroyed), the briefing lists them.
- **Where they are.** `tools/city/sensitive.py` links a position (longitude, latitude) to the map's building and only keeps the sites **inside the 600 m play disc** (outside the disc,
  neither infected nor civilians appear and the aim cannot reach: a site outside the zone would be useless). The sites were searched on the web, then confirmed by OpenStreetMap (Overpass extract,
  `tools/city/sites_osm.json`) and by the national geocoder (Base Adresse Nationale), and snapped to the footprint of the map's building.
  **Twelve sites, at least one per sector** (in parentheses: distance from the center of the zone; the hotspot is drawn among those at 570 m or less):
  *Latin Quarter*: Hôtel-Dieu (hospital, 426 m), Préfecture de Police (386 m), police station of the 5th and 6th (178 m), town hall of the 5th (598 m: at the edge of the disc, it counts double but cannot be drawn
  as the hotspot). *Montmartre*: police station of the 18th (453 m), town hall of the 18th (495 m). *Les Halles*: Sûreté territoriale (351 m, in a very large 124 × 76 m building, probably that of the Poste du Louvre), former town hall of the 2nd (470 m: it is no
  longer a town hall since the merger into Paris Centre, OpenStreetMap still holds it as one; the game's name says so), Champs-Élysées clinic (435 m). *La Défense*: La Défense police station
  (426 m), Arche district town hall (504 m). *Stade de France*: Grand Stade clinic (529 m).
- **Moved discs.** In their original disc, Montmartre, La Défense (except the police station) and the Stade had none of these sites: the nearest were 600–760 m away. `ZONE_CENTER`
  (`tools/city/rezone.py`) and the `zone` key of each mission therefore changed: **Montmartre 204 m to the north** (center (40, −200); the Sacré-Cœur, the place du Tertre and the Abbesses stay in
  the disc, Pigalle leaves it), **La Défense 170 m to the north** (0, −170), **the Stade de France 130 m** (120, 250 instead of 0, 300: three of the four stands stay within 350 m of the center, the radius
  of the assaults and of the "hold" objectives of mission 5, as before). Les Halles and the Latin Quarter keep their disc. What the move changes, measured on the maps: residents of the disc
  99% (Montmartre), 100% (La Défense) and 83% (Stade) of the former total; candidates for the "20 residents" assaults at La Défense 24 instead of 35 (radius 400 m); in Montmartre, 264 buildings with 5 residents
  or more within 350 m (231 before). The evacuation points and metro entrances were recomputed (`rezone.py`): Montmartre keeps 2 entrances that are real stations (Anvers) instead of 4 (Pigalle leaves the disc).
  The orbits, waves and objectives of the missions do not change (they are measured from the center of the zone).
- **Completing.** `python3 tools/city/sensitive.py --fetch` (network: Overpass) refreshes `tools/city/sites_osm.json` (hospitals, clinics, police stations and town halls from OpenStreetMap around the zones),
  which the script then reads by itself; `--osm export.json` reads another one. Hand-written sites (`SITES`) take precedence; `EXCLUDE` discards, with its reason, an OpenStreetMap object that is not one
  (a medical office tagged as a hospital, brigades). The report flags sites **outside the zone**, **duplicates** and those whose position is far from the chosen building ("TO CHECK"): to be reviewed before
  keeping a line (an OpenStreetMap point sometimes lands on the neighboring monument). To change a zone center: `ZONE_CENTER`, then `python3 tools/city/rezone.py <sector>`, then the mission's `zone` key, then `sensitive.py`.

**Infection hotspot (boss).** `boss` key of each mission (`{t, zombies, hp_mult, burst_s, points, site}`); `Director` (outbreak, victory), `BuildingSystem` (infected coming out,
sturdiness), `Priority` (URGENT banner).
- At time `t` (2:30 in sectors 1 to 3, 2:50 at La Défense, 3:10 at the Stade de France; 4:00, 4:20 and 4:40 before lot 10), **a strategic site of the sector** (drawn with the scenario's generator: the daily challenge therefore has the
  same hotspot for everyone) becomes the hotspot; **failing that, the mission's `site` building** (the largest inhabited building of reasonable size — 8 to 40 residents, compact shape — within 420 m of the center of the zone, excluding monuments, stations and the stadium, picked once
  and for all on the map: no name is invented, the banner just says "HOTSPOT"). Its residents are already lost (they count neither in losses nor in blunders), **50 infected** are inside and come out through the door, one every 0.5 s, and the
  building is **4 times sturdier** than a building of its height (at least four 105 mm shells). The 50 does **not** follow the Recruit multiplier.
- Red in the scene, on its frame and on the minimap; **level 6 URGENT** banner ("RAZE THE HOTSPOT", remaining sturdiness, infected still inside), above any other emergency;
  the Recruit's assisted aim goes to it. The radio announces it and reminds at 90 s and 30 s before dawn, **as text only**: the radio voices are recordings, and no
  line was recorded for this event.
- **The night is only won if the hotspot is razed**: at dawn, a hotspot still standing loses the sector ("The infection hotspot was not razed"). Razing it kills the infected left inside,
  earns the `points` bonus (1,200; 1,500 in sectors 4 and 5), added to the debrief ("Infection hotspot razed"); the debrief states "razed" or "standing".
- No hotspot in Endless Night, on a generated city, or if no building is possible. The test robot razes it with the 105 mm as soon as it has broken out.

**Recruit.** New `zombies` key in `data/difficulty.json` (0.5 in Recruit, 1 elsewhere), applied **in addition to** `waves` and `start` (0.7 × 0.5 = 0.35: half as many infected
as before). The floors of a group (3 infected) and of an assault (2) drop in the same proportion (2 and 1), otherwise the small groups would not have been lightened; those of the
hunt objectives (10 infected) and interception objectives (8) do not move, the radio cannot say fewer. Measured over the five missions (starting infected, waves, assaults, breaches: `_zombie_load`):
**0.49 to 0.59 of the former Recruit total** (the rest comes from the special waves, which Recruit does not have all of, and from breaches, which keep a floor of 1). Veteran and Nightmare are
unchanged. With the hotspot, the whole night has **more** infected than before in sector 1 in Recruit (34 + 50 against 69).

**Interpretations to confirm.** (1) "Counts double": I kept civilians lost **and** saved, in the loss threshold and in the score, not objective rewards. (2) The hotspot
is "per level": it exists at all three difficulties and it is **mandatory** to win; disabling it in Veteran or Nightmare would require a `boss` key per level in
`data/difficulty.json` (not done). (3) "Multiply by 0.5": applied to the **current** Recruit count, not replaced by 0.5 (which would have given 0.5 instead of 0.35).
Settings: `t`, `hp_mult`, `burst_s`, `points`, `site` in the missions; `occ_min` and `weight` in `data/sensitive.json`.

#### What is verified, and what is not (lot 9)

- **Verified**: the syntax of the 42 scripts (the `gdparse` parser from gdtoolkit 4.5.0: syntax only, not types); the data (valid JSON, `tools/city/sensitive.py`
  reproduces `data/sensitive.json`, the twelve sites find their building by the same point test as the game, in the zone; connected network, 9 reachable evacuations, 8 metro entrances in the disc and valid fallback building in the five sectors, measured in Python on the files); the Recruit's headcount (Python calculation that repeats `apply_difficulty` on the five missions).
- **Verified by the test suite** (GitHub Actions, Godot 4.7.2 engine, `.github/workflows/build.yml`, dry run of 2 December 2026 on the development branch): **0 failures**, including all the lot 9
  tests (twelve sites found in their zone, double count, outbreak and destruction of the hotspot, fallback, Recruit with half as many infected) and the robot's games in Montmartre with the moved disc
  (4 victories out of 4). The same run produces the `.exe`, the `.deb`, the macOS app and the `.dmg`, and the exported-binary checks (`--export-check`) pass. The first run (tag `v1.1.0`) had two failures, fixed:
  the hotspot's radio events, which have no voice (the test now accepts them as text only), and the street civilians test, which assumed that a game without infected stops by itself at 30 s.
- **Not verified**: the robot on the other sectors and the judgment of the hotspot's balance (`godot --headless --path . -s tests/sim_test.gd -- --botsonly --bots=16`, sector and difficulty of your choice); the screenshots;
  the rendering of the hotspot's labels and banner with the new site names (no test looks at the image).
- **Never played by a human**: sturdiness (×4), rate (one exit per 0.5 s), date (2:30 since lot 10), bonus and obligation to raze the hotspot are starting values. In Recruit, the hotspot is the
  only moment when the player must switch to the 105 mm under pressure: to be watched.

### Shorter games, scattered infected, streets full of fleeing civilians (lot 10)

Three requests, handled together: "a game is too long, remove 2 minutes"; "when the zombies appear in large numbers at the end of the game, they are all
grouped: leave them in the same zone but scatter them"; "I want many more civilians in the streets, they must flee the zombies, and the zombies must
follow them". My interpretation choices are given below: they are mine, to be confirmed.

**1. Two minutes less.** The five sectors shorten by 120 s; the waves, objectives and infection hotspot are re-dated within the remaining time, and a few
assaults, metro groups and breaches are removed, so that the number of infected per second does not drop (it rises by 3 to 13%: the night is shorter, not calmer).

| Sector | Duration | Infection hotspot | Waves | Total infected | Infected per second |
|---|---|---|---|---|---|
| Latin Quarter | 7:00 → **5:00** | 4:00 → **2:30** | 13 → 9 | 96 → 74 | 0.229 → 0.247 |
| Montmartre | 7:00 → **5:00** | 4:00 → **2:30** | 21 → 15 | 115 → 89 | 0.274 → 0.297 |
| Les Halles | 7:00 → **5:00** | 4:00 → **2:30** | 23 → 16 | 120 → 89 | 0.286 → 0.297 |
| La Défense | 7:30 → **5:30** | 4:20 → **2:50** | 18 → 14 | 88 → 73 | 0.196 → 0.221 |
| Stade de France | 8:00 → **6:00** | 4:40 → **3:10** | 19 → 15 | 125 → 96 | 0.260 → 0.267 |

(Total infected: start, waves, assaults, breaches, before the difficulty multiplier, without the 50 of the hotspot.) The ten objectives of each sector are kept, re-dated;
the loss thresholds, the play zone, the sturdiness and the 50 infected of the hotspot do not change. **The hotspot leaves 30 s less to raze it**: 150 s instead of 180 s in sectors 1 to 3
(160 s instead of 190 s at La Défense, 170 s instead of 200 s at the Stade de France). The daily challenge uses the shortened sectors; Endless Night has no duration, but its waves are scattered and its streets populated like those of the sectors.

**2. Scattered infected, in the same zone.** Before, a `streets` wave placed clusters of 3 to 6 infected on **a single street segment**, 1 m from one another
(`spawn_cluster`): a large group arrived in a heap. Now (`Crowd.spawn_spread`, `spawn_scatter`) the spawn point is drawn in the same ring as before, then each
infected is placed **on a segment drawn at random among those within 60 to 100 m of that point** (depending on the headcount), at least 6 m from the others; beyond 12 infected, the wave
is spread over several spawn points drawn in the same ring, always inside the play zone. This applies to everything that appears in numbers:
- the mission's `streets` waves, the game start (in groups of 6 over 70 m) and the groups of the hunt objectives (each on a segment drawn within the objective's radius, at least 5 m from the others);
- the metro groups: they come out of the entrance already spread over 1 to 26 m of street, and **each has its own destination** (a different segment within 70 m of the group's
  common destination, renewed every 40 s): the group walks in the same zone, without arriving in a heap;
- exits from a building (the hotspot, an intrusion): each infected comes out at most 6 m from the door, on either side, instead of all at the same point.

**3. Many more civilians in the streets, who flee and whom the infected follow.**
- **Three times as many**: 120 civilians in the Latin Quarter and Montmartre, 135 in Les Halles, 105 at La Défense, 90 at the Stade de France (`rules.amb_target`, 40 / 40 / 45 / 35 / 30 before),
  one building exit every 0.5 s (`amb_spawn_s`, 1.6 s before); three quarters are already in the streets at time zero.
- **They see from afar and bolt**: at 60 m from an infected (`amb_fear_m`, 45 m before) a civilian gets scared (it runs 15% faster) and, if it was running toward the infected or is at 18 m or
  less, picks a new goal: preferably an evacuation point, always **at least 25 m further from the infected** than it is, with a first step that does not go toward it
  when it is within 35 m. Cornered, it dashes to the end of the segment, the opposite way, and hides there.
- **The infected follow them**: a free infected (not at a door, not feeding, not in a pack, not drawn by a decoy) that sees a street civilian at 60 m (`amb_chase_m`, 28 m before; 14 m
  if it was rushing to a door) sets off behind it: it speeds up (×1.7 for a walker, ×1.3 for a runner), **recomputes its path every 0.8 s** toward the civilian's position, and
  follows it as long as it stays within 120 m (`amb_follow_m`) and for at most 18 s (`amb_chase_s`, 12 s before). If the civilian disappears (leaves the zone, devoured), it goes to the place where it
  last saw it, then resumes its route. A civilian caught up with is devoured (on contact, at 2.5 m) and gets back up as an infected 6 s later, as before.
- **The computation stays light**: at most 10 infected paths and 8 civilian paths per 0.2 s step, and the characters are traversed in turn (the starting point rotates from one step to the
  next): neither the infected nor the civilians are deprived of their turn when the crowd is dense. In lot 8, the infected looking for prey and the fleeing civilians shared the same path budget, always traversed in the same order: in a dense crowd, the
  former used up the budget and the civilians only reacted at close range.
- **Their loss weighs less**: with 3 times as many civilians running in front of infected that follow them, counting each as a full loss would make every sector fall. A street
  civilian who is devoured or hit by a shell only weighs **30% of a loss** in the defeat threshold and in the score penalty (`rules.amb_lost_weight`, 1 if the rule is missing; fractions
  accumulate: 10 street civilians make 3 losses). The real counters (`eaten`, `collateral`, `dead_by`) keep the true number of dead, the streak is broken as soon as a shell hits
  a street civilian, and the debrief lists them apart ("street civilians devoured", "street civilians killed by your shots", with their share); the briefing says so.
- **The URGENT banner**: an infected that only threatens street civilians is now only a **level 1** emergency (instead of 2 or 4, crosshair pull 0.5): otherwise, with dozens of
  civilians running, the banner and the Recruit's assisted aim would have jumped from one infected to another nonstop. As soon as a civilian to protect (out of a building) is threatened, that is the one that counts.

**Measured** (3 December 2026, GitHub Actions, games of the test robot described in "Balance": 16 games per cell, seeds 9000 + 31·i, i.e. the first 16 of the 32 of the tables of
26 November; a victory is counted at dawn, or earlier when not a single infected remains and the hotspot is razed).

| Victories · average duration | Recruit | Veteran | Nightmare |
|---|---|---|---|
| Latin Quarter | 16 / 16 · 279 s | 16 / 16 · 295 s | 16 / 16 · 300 s |
| Montmartre | 16 / 16 · 296 s | 16 / 16 · 300 s | 10 / 16 · 279 s |
| Les Halles | 16 / 16 · 291 s | 16 / 16 · 300 s | 9 / 16 · 284 s |
| La Défense | 16 / 16 · 330 s | 15 / 16 · 328 s | 6 / 16 · 254 s |
| Stade de France | 16 / 16 · 342 s | 16 / 16 · 352 s | 14 / 16 · 356 s |

| Civilians lost per game (threshold) | Recruit | Veteran | Nightmare |
|---|---|---|---|
| Latin Quarter | 13.0 (88) | 17.4 (74) | 28.3 (55) |
| Montmartre | 15.7 (83) | 20.1 (70) | 39.8 (52) |
| Les Halles | 16.9 (112) | 29.2 (94) | 60.9 (70) |
| La Défense | 34.6 (128) | 70.0 (108) | 75.9 (80) |
| Stade de France | 1.2 (136) | 16.1 (115) | 39.4 (85) |

- **Recruit and Veteran remain easy for the robot**: 80 victories out of 80 in Recruit, 79 out of 80 in Veteran (at La Défense in Veteran, 15 out of 16 against 24 out of 32 on 26 November); average losses
  stay below a third of the threshold, except at La Défense in Veteran (65%). **Nightmare becomes hard again for the robot** in four sectors out of five: 10, 9 and 6 victories out of 16 at
  Montmartre, Les Halles and La Défense (31, 29 and 11 out of 32 on 26 November), 14 out of 16 at the Stade (24 out of 32), 16 out of 16 in the Latin Quarter (32 out of 32). I did not isolate the cause: there are 3 to 13%
  more infected per second, 30 s less to raze the hotspot and many more street civilians devoured (13 to 30 per game in Nightmare, 0.3 loss each). I did not touch it: the request
  of 26 November was toward an easier game, not toward a Nightmare with nothing at stake.
- **Street civilians** (Veteran): 7, 11, 20, 19 and 16 devoured per game (Latin Quarter, Montmartre, Halles, Défense, Stade) for 160 to 400 who reach an exit; 0.6 to 3 hit by the robot's shells.
- **A player who does nothing** (`--idle` option, Veteran, six seeds) loses in 262, 244, 270, 249 and 195 s on average (earliest 241, 211, 246, 230 and 175 s): before lot 10, 218 to 334 s.
  It always falls before dawn (300 to 360 s) but only just in sectors 1 and 3 (30 to 40 s on average).
- **The chase is visible**: without a player, in Montmartre, the first 90 seconds (`--lot10` test) count at most 14 infected following a civilian at the same time (19 different ones), 12 civilians
  fleeing at once, never fewer than 97 street civilians after 10 s, 96 arrivals at an exit and 3 street civilians devoured. In Les Halles, with an idle player (the probe lets the crowd run for 300 s, even if the sector fell at 250 s), up to 90 infected are chasing
  at the same time, among 320 infected and 130 street civilians in the zone.
- **Computation cost** (without rendering, idle player, 300 s): 1.7 ms per simulation step on average in Les Halles (6.4 ms at worst) and 1.5 ms in Montmartre (7.7 ms at worst). Rendering 120 civilians and hundreds
  of infected was not measured.

**Interpretations to confirm.**
(1) "Remove 2 minutes": 120 s less **in the five sectors**, with almost as many infected per second (so 17 to 26% fewer infected in total). If you wanted the same density
of infected per second but not fewer infected, or a duration chosen per sector, just change `duration_s` and the wave dates. (2) "At the end of the game": I scattered **every**
appearance in numbers, not only those at the end (the hotspot, the last waves, the metro, the objectives, the start). (3) "Many more": three times as many street civilians, and
**30% of a loss each** (`amb_lost_weight`): that is my setting, not yours; at 1, each counts a full loss (tested in the sense of the tests, not measured with the robot).
(4) "The zombies must follow them": any free infected within 60 m of a street civilian follows it, for at most 18 s; it is not an endless hunt, otherwise the infected would have left the buildings
and the game would have changed in nature.

#### What is verified, and what is not (lot 10)

- **Verified by the test suite** (GitHub Actions, Godot 4.7.2, `--lot10` then the full suite, development branch): `--lot10`: **21 checks, 0 failures**; full suite: **634 checks, 0 failures** (140 s). They check the data of the five missions (durations, infected per second, dates of the waves and of the hotspot, street civilians),
  the scattering (30 infected of a large wave at 24.8 m on average from their nearest neighbor, against 1.1 m in clusters; a wave of 10 on 10 different segments within 100 m of its spawn point;
  game start, mission wave, objective group, exit through a door), the weight of street civilians (threshold, score, blunders, debrief, missing rule), fear at 40 m, the chase and its end when the prey
  disappears, the level of the URGENT banner and a 90 s game in Montmartre. The syntax of the modified scripts is checked by `gdparse` (gdtoolkit: syntax only, not types).
- **Not verified**: everything that depends on a human or on an image. The rendering of the crowd (120 silhouettes running, infected following them: readability of the thermal view, impression
  of a "living" street), the comfort of the URGENT banner with so many civilians, the frequency of chases and the 30% share are starting settings. The test robot reads neither the banner
  nor the debrief, and uses neither the red squares nor the guided shells.
- **Never played by a human.**

## Score, streaks, stars and grades

The mission ends with a **debrief**: grade (S, A, B, C or D), stars (three per mission), score, detailed breakdown
of the bonuses and, for the next grade or star, what you were missing ("you were 412 points short of an A").

- **Eliminations**: 10 points per infected (14 for a runner, 6 for an infected shot inside a building), multiplied
  by the current **streak**: ×2 from 5 eliminations in a row, ×3 from 15, ×4 from 30.
- **A blunder breaks the streak**: a civilian killed by your shots or buried under a building that was still holding (−150 points each) resets the
  streak and the multiplier to zero. A devoured civilian costs −40 points, as does a civilian buried under a building that was already lost (advice
  RAZE: YES); a saved civilian earns +120 points (never multiplied).
- **End bonuses** (on victory only): 8 points per protected living civilian, 20 points per civilian of margin
  before the loss limit, 2 points per remaining second.
- **Effective heavy shells**: share of the 40 mm and 105 mm shells that hit at least one infected. The 25 mm, which fires
  30 rounds per second, is not counted.
- **Grade**: the mission's `score_targets` thresholds, in the order C, B, A, S (Latin Quarter: 3,000, 5,500, 8,500, 12,000;
  Stade de France: 5,000, 9,000, 14,000, 20,000). Below the first threshold, the grade is D.
- **Stars**: a list of conditions per mission (`stars`). Available types: `win`, `lost_max`, `collateral_max`,
  `destroyed_max`, `kills_min`, `saved_min`, `score_min`, `rating_min`, `objective`, `objectives_min`.
  Latin Quarter: hold the sector, lose fewer than 25 civilians, complete 3 secondary objectives out of 5. Stars and grades
  do not change with the difficulty.
- The displayed total never drops below zero; the subtotal, however, can be negative (it is then shown in red).
- The whole scale is in `data/scoring.json` (`points`, `chain_tiers`, `feed_s` = display time of the points feed).

The debrief has three pages, **SUMMARY**, **OBJECTIVES** and **PROGRESS** (arrows ← →, or Tab). The objectives page shows those the
radio announced (completed or failed, with the reason) and, for the hidden objectives, those that were found; the others
stay hidden ("? ? ?").

## Mission objectives

During the mission, the radio entrusts **secondary objectives**: at most two at a time (`max_active_objectives`), each
with a time limit, a point reward, a marker on the view (diamond, or an arrow at the screen edge when out of view,
with the distance), a marker on the map and a line in the panel at the right of the screen (title, timer, progress).
**Hidden objectives** are never announced: a banner appears when you complete one.

| Type | Principle |
|---|---|
| `evac` | an inhabited building has just been infiltrated; save `count` civilians (reaching an evacuation point) before the time limit. The building is chosen within `max_evac` m (300 by default) of an evacuation point. |
| `hunt` | neutralize `count` infected before the time limit |
| `hold` | infected (`zombies`, plus reinforcements dated in `reinforce`) besiege a building: none may enter before the time limit; the objective is lost if the building is destroyed |
| `intercept` | a marked group of `count` infected appears in the streets: wipe it out before it reaches the buildings (`allow` entries tolerated) |
| `shell_kills` (hidden) | `value` infected neutralized by a single shell |
| `long_shot` (hidden) | an elimination at more than `value` meters |
| `chain` (hidden) | `value` eliminations in a row without a blunder |
| `clean_run` (hidden) | `value` seconds without a collateral victim |
| `sharp` (hidden) | `value` heavy shells in a row that hit at least one infected |

The objectives are described in `data/mission_01.json` (`objectives` key: `id`, `kind`, `type`, `t` = appearance time in
seconds, `duration`, `title`, `text`, `reward.points`, plus the type's parameters). An objective fails if its time runs
out, if the targeted building is destroyed or if the objective becomes impossible; it is dropped at the end of the mission.

**The radio says exactly what the game asks.** Durations, numbers of civilians, numbers of infected and group sizes
are pronounced from prerecorded phrases: an objective's values must therefore land on the values provided
in `data/radio_script.json` (durations from 30 to 180 s in steps of 10, civilians from 2 to 12, infected to neutralize from 10 to 40 in
steps of 5, groups from 8 to 30 in steps of 2). The `_test_objectives` test checks this and also checks that the voice bank
contains all the necessary phrases.

## Progression, workshop and medals

Each mission earns **experience (XP)** and **support credits (CR)**. Cumulated XP sets the **rank**; credits
are exchanged for upgrades at the **workshop** (A key at the briefing and at the debrief). Everything is kept in a profile.

**Profile.** `profile.json` file in the game's data folder (under Linux:
`~/.local/share/godot/app_userdata/Paris Night Gunship/`: the folder kept the name of the working title, set by `custom_user_dir_name` in
`project.godot`, so that already saved profiles remain readable). Writing is atomic (temporary file then rename). An
unreadable file is copied to `profile.json.bad` and the profile starts from zero, without blocking the game; unknown identifiers are discarded
and levels brought back within their bounds. `--profile=path.json` uses another file, `--noprofile` a fresh profile that is
never saved. Automatic tests (`--autopilot`) never write to the real profile. The profile also keeps the chosen language (`settings.lang`) and the check for updates
at launch (`settings.update_check`, true by default).

**XP and credits** (`data/progression.json`, keys `xp` and `credits`):

| | per score point | victory | per star | per objective | per hidden objective | new star | best grade | defeat |
|---|---|---|---|---|---|---|---|---|
| XP | 0.1 | +150 | +100 | +40 | +60 | +80 | +60 | 40% kept |
| Credits | 0.01 | +50 | +40 | +15 | +20 | +60 | +40 | 50% kept |

The "new star" and "best grade" bonuses are only paid once per condition. Medals and promotion bonuses
are added to them. The crew perks "Mentor" and "Quartermaster" increase XP and credits by 5 to 15%.

| Rank | Required XP | Promotion bonus |
|---|---|---|
| Sergeant | 0 | — |
| Staff Sergeant | 1,000 | 100 CR |
| Warrant Officer | 2,600 | 150 CR |
| Chief Warrant Officer | 4,800 | 200 CR |
| Sergeant Major | 7,600 | 250 CR |
| Lieutenant | 11,000 | 300 CR |
| Captain | 15,500 | 400 CR |
| Major | 21,000 | 500 CR |
| Lieutenant Colonel | 28,000 | 650 CR |
| Colonel | 37,000 | 800 CR |

Order of magnitude (estimate from the profile test, not measured with players): a victory graded B earns about
1,200 XP and 300 CR; the complete workshop costs 29,300 CR.

**Workshop** (`data/upgrades.json`): 26 upgrades of 3 levels, i.e. 78 levels. Each level has a credit cost and a
minimum rank; levels are bought in order.

| Section | Upgrades |
|---|---|
| 25 mm, 40 mm, 105 mm (one series per weapon) | ammunition and regeneration (ammo crates, magazines, shell hold), accuracy (dispersion −10 / −20 / −30%), damage and blast radius, rate of fire |
| Sensors | high-magnification optics, shot predictor, laser designator (see below) |
| Supports | howitzer barrage, reconnaissance drone, sound decoy, ammo drop (see "One-off supports") |
| Crew | reinforced doors (+10 to +30%), evacuation guide (civilians +8 to +24% speed), intelligence officer (+10 to +30 s per objective), gunnery instructor (a blunder only resets 75, 50 or 25% of the streak), stoker (ammunition regeneration), mentor (+XP), quartermaster (+credits) |

An upgrade's effects apply at mission launch: when leaving the workshop after a purchase, the game
rebuilds the world with the new weapons. Each level states the **total** effect (not the increment), in `effects`:

- `w0.<stat>`, `w1.<stat>`, `w2.<stat>` (or `w*.<stat>` for all weapons): **relative** variation of a characteristic of
  `data/weapons.json` (`ammo`, `rpm`, `dispersion_mrad`, `damage_person`, `damage_building`, `splash_radius_m`, `flash_radius_m`,
  `regen_per_s`). 0.2 means +20%; percentages from several sources add up; ammunition and rate of fire are rounded and
  values do not drop below a floor (`MIN_STAT` in `scripts/meta/upgrades.gd`).
- `mod.<key>`: **absolute** setting read by the game with `ctx.mod(key)`. `predict`, `zoom_max` and `laser` take the maximum;
  `door_hp`, `civ_speed`, `obj_time_s`, `chain_keep`, `xp_bonus` and `credit_bonus` add up; `sup_barrage`, `sup_drone`,
  `sup_decoy` and `sup_drop` give the level of each support (0: not bought). The added objective
  time limits (`obj_time_s`) must remain multiples of 10 and not exceed 180 s in total: the radio can only pronounce
  these durations (the test checks it).

**Sensors.**

- *High-magnification optics*: maximum zoom ×10, ×12, ×16; the minimum field goes from 0.45° to 0.36°, 0.30°, 0.23°.
- *Shot predictor*: a shell takes 0.8 to 1.5 s to land, and the infected move during that time. Every 0.25 s the
  game measures the movement of the people near the reticle. **Level 1**: anticipation marker (dotted circle the
  size of the blast, cross) where the infected cluster nearest to the reticle will be when the shell arrives, with a line
  from its current position (yellow; green when the reticle is already in the circle); out of view, an arrow at the screen
  edge. **Level 2**: estimate of the infected the current shot would hit on arrival ("AT IMPACT ~N INFECTED",
  under the rangefinder). **Level 3**: same estimate for civilians ("~N CIVILIANS EXPOSED", which flashes) to avoid a blunder.
  An aberrant measurement (reused character, movement above 6 m/s) is ignored. These are estimates: they do not
  account for shot dispersion or changes of direction.
- *Laser designator*: right click (or E) designates the infected nearest to the reticle, within a radius of 30 m (**level 1**),
  60 m (**level 2**) or 100 m (**level 3**); the gun pod follows it (four green corner brackets and the "LASER LOCK" label). The
  lock breaks if you clearly turn the gun pod away (more than 2.5 times the radius, at least 70 m), if the target disappears (level 1)
  or if there is no infected left within range. **Level 2**: a new infected near the fallen target is designated automatically, and
  the aim is advanced by the distance the target will cover during the shell's flight. **Level 3**: as long as the lock holds, the
  dispersion of the 40 mm and 105 mm is halved (measured: 7.8 m → 3.9 m for the 40 mm).

**Medals** (`data/medals.json`): 61 medals in three ranks (18 bronze at 40 XP + 20 CR, 27 silver at 100 XP + 50 CR, 16 gold at 250 XP + 120 CR),
each earned only once and credited at the end of the mission. A medal has a list of conditions `[fact, operator, value]`
(operators `>=`, `<=`, `==`), all true. Facts of a mission: `won`, `kills`, `saved`, `lost`, `collateral`, `eaten`,
`destroyed`, `chain_best`, `clean_best` (streak without a blunder, even with the gunnery instructor), `score`, `rating` (0 D to 4 S),
`stars`, `accuracy` (%), `shells_heavy`, `obj_done`, `obj_total`, `objectives_all`, `hidden_found`, `hidden_total`, `hidden_all`,
`max_kills_shell`, `max_kill_range`, `hit_streak_best`, `protected`, `time`, `diff` (difficulty: 0 Recruit, 1 Veteran, 2 Nightmare),
`kills_w0` to `kills_w2`, then, for the special infected, supports and modes: `specials`, `kills_colossus`, `kills_screamer`,
`kills_alpha`, `supports` (calls), `support_kills`, `mut_n` (active mutators), `e_waves` and `e_minutes` (Endless Night). Career facts
(prefix `c_`): `c_missions`, `c_wins`, `c_kills`, `c_saved`, `c_collateral`, `c_obj`, `c_hidden`, `c_stars`, `c_medals`,
`c_upgrades`, `c_grade`, `c_xp`, `c_sectors` (different sectors won), `c_nightmare` (Nightmare victories), `c_daily_wins`,
`c_streak` (best daily challenge streak), `c_endless` (best Endless Night wave), `c_specials`, `c_colossus`, `c_supports` and
`shop_complete`. Medals that depend on other medals are evaluated in several
passes (5 at most): for example `collector` (12 medals obtained), `shop_first` and `shop_all` (first purchase, complete workshop).

**Cosmetics** (`data/cosmetics.json`): purely aesthetic, four slots.

| Slot | Choices | Effect |
|---|---|---|
| Badge | 13 (chevrons, star, wings, crescent, Lorraine cross, ship, shell, lightning, eye, laurels, shield, skull, crown) | drawn at the briefing and the debrief (primitives in coordinates −1 to 1 in the file) |
| Thermal filter | 7 (white, phosphor green, amber, glacier blue, sepia, infrared, purple) | image tint, with its own tint for zombies and civilians so that they stay distinct |
| Reticle | 6 (classic, thin line, thick line, cross, dotted, chevron) | line thickness, solid or dotted ring, center mark |
| Radio voice | 5 (standard, deep, high, degraded link, clear link) | pitch, cutoff frequency and saturation applied to the "Radio" bus |

A cosmetic is unlocked by default, by rank, by medal or with credits (with a minimum rank). Purchases and selection are
made at the workshop, CUSTOMIZE section, and apply immediately.

**Debrief.** It now has three pages (arrows ← →, or Tab): SUMMARY, OBJECTIVES and **PROGRESS** (XP earned per line, rank
bar, credits, medals obtained, promotions and unlocked items).

## Campaign, sectors and difficulties

The campaign has **five sectors**. Each has its real map, its waves, its objectives, its grade thresholds and its three stars
(fifteen in all). A sector opens when the total of stars earned across all sectors reaches its threshold
(`unlock` in `data/campaign.json`). For each star condition, the best result ever obtained counts: replaying
a sector can only increase the total. Stars earned in Recruit count like the others.

![Campaign map: open and locked sectors, stars, star conditions and difficulty (test profile)](docs/campagne.png)

| Sector | Opens at | Duration | What sets it apart |
|---|---|---|---|
| **Latin Quarter** (`mission_01`) | 0 stars | 5 min | Notre-Dame, the Seine and its islands, the Panthéon, the Luxembourg garden; spaced-out waves, widest loss threshold: the learning sector |
| **Montmartre** (`mission_02`) | 2 stars | 5 min | the Sacré-Cœur hill, Pigalle, up to the Gare du Nord: alleys 6 to 8 m wide between tightly packed buildings, where a 105 mm shell does chain damage; many assaults on doors |
| **Les Halles** (`mission_03`) | 4 stars | 5 min | the Forum des Halles, Saint-Eustache, Beaubourg, the Louvre: very dense district, almost no park; eight metro entrances, all real stations, from which groups burst out (`metro` wave, announced by the radio, entrances marked in blue on the view and on the tactical map; the other four sectors also have their metro groups) |
| **La Défense** (`mission_04`) | 7 stars | 5 min 30 | the Grande Arche and towers over 100 m that mask shots, up to 24 civilians per tower, doors that are sturdier the more populated the building is, more runners |
| **Stade de France** (`mission_05`) | 10 stars | 6 min | the Saint-Denis stadium and the canal, with four stands of 70 to 100 civilians; assaults target the stands and a heavy shell on one of them costs a large share of the loss threshold |

**Campaign map.** K key at the briefing and at the debrief: a stylized map of the capital (north at the top, ring road, Seine,
sectors linked by a curve, stars earned and padlocks on closed sectors) and, on the right, the chosen sector's sheet:
description, features, best score, best grade, highest difficulty won, star conditions. ← → or Tab
change sector, ↑ ↓ or 1 2 3 the difficulty, Enter opens the sector's briefing (a double-click on a sector too), Esc
goes back. A closed sector says how many stars are missing. At the debrief, the game announces the sector the result has just
opened, or what remains to be won for the next one. The game resumes at the last sector played.

**Difficulties** (`data/difficulty.json`). Chosen at the briefing (buttons, or ↑ ↓) or on the map. The original mission is never
modified: the game builds a transformed copy at launch (`Campaign.apply_difficulty` in `scripts/meta/campaign.gd`).
The numbers the radio has to pronounce (infected to neutralize, group size) are rounded to the values the voice can say.

| | Recruit | Veteran | Nightmare |
|---|---|---|---|
| Headcount of waves, assaults, reinforcements and hunt objectives | ×0.7 | ×0.8 | ×1 |
| Infected present at the start | ×0.7 | ×0.8 | ×1 |
| Second headcount multiplier (`zombies`), applied to the two previous lines; the floors of a group (3) and of an assault (2) drop in the same proportion, those of the hunt objectives do not move (see "Strategic sites… (lot 9)") | **×0.5** | ×1 | ×1 |
| Threshold of civilians lost | ×1.6 | ×1.35 | ×1 |
| Infected hit points | ×0.8 | ×0.9 | ×1 |
| Share of runners | ×0.3 | ×0.6 | ×1 (capped at 70%) |
| Door resistance | ×1.6 | ×1.4 | ×1.1 |
| Duration of a meal of infected shut in with civilians (civilians devoured more slowly) | ×1.6 | ×1.25 | ×1 |
| Respite before the first meal of an overrun building (time to see the alert and fire at the door) | 14 s | 8 s | none |
| Share of civilians killed by your own shots that counts toward the loss threshold | 50% | 60% | 100% |
| Heavy shell impact indicator | yes | yes | **no** |
| Aim pulled toward the urgent area (see "Knowing what to do now") | **yes** | no | no |
| Red squares on infected hidden behind a building, and guided shots (see "Reduced zone… (lot 8)") | **yes** | **yes** | no |
| XP / credits earned | ×0.7 / ×0.8 | ×1 / ×1 | ×1.6 / ×1.4 |

Score, stars and medals always count *all* civilians killed by your shots: only the defeat threshold is more
forgiving (the briefing says so). These levels were **eased in November 2026** (feedback "the game is a bit too hard"):
Veteran is no longer the raw setting of the missions but a slightly lightened one, and Nightmare takes up roughly the former Veteran. A
second round of feedback (25 November: "still too hard, I lose civilians without understanding why") added the slower meals, the
respite before the first meal, Recruit by default until something is won, and above all the explanation of losses (see "Understanding losses
and knowing when to raze").

![Latin Quarter briefing in Veteran: objective, loss threshold and the share of friendly fire that counts toward it, stars to win, difficulty](docs/briefing.png)

As long as no mission has been won, the game suggests Recruit, unless you chose another difficulty yourself (at the briefing, on the map
or for a mode); after a first victory it resumes the last level played (Veteran by default). A difficulty saved by an
older version, without the player having chosen it, is therefore ignored until the first victory. Veteran is the
reference setting: the grade thresholds and star conditions are calibrated on it (with a robot only, see
"Balance"). Grades and stars do not change with the difficulty, but the mission itself becomes easier or
harder. Each sector's sheet keeps the highest difficulty won, and two medals are tied to it (win in Veteran or higher,
win in Nightmare).

**Adding a sector.** Copy a `data/mission_0X.json`, change its `city` key (`file`: name of a file in `data/cities/`; or, for a generated city, `seed`, `size`, `style`: `latin`,
`montmartre`, `halles`, `defense` or `stade`), its waves, objectives and thresholds, then add an entry to `data/campaign.json` (`id`,
`file`, `name`, `tag`, `map`: position [x, y] from 0 to 1 on the map, `unlock`, `text`, `features`). Settings used by the
hardest sectors:

- `metro` wave: `count`, `r_min` and `r_max` (distance from the metro entrance to the orbit center);
- `assault` wave: `min_occ` (minimum residents of the targeted building) and `min_aim` (minimum distance from the aim, in meters);
- `breach` wave: `max_occ` (maximum residents, 30 by default, so that a breach does not expose dozens of civilians);
  mission key `start_max_occ` (16 by default) for the building already infested at the start;
- rules `door_big_free` (40 by default) and `door_big_div` (100): beyond `door_big_free` residents, the door holds
  longer (one `door_big_div`-th more per extra resident);
- tall buildings have more hit points, up to double those of a 22 m building (`HP_TALL_MAX` in
  `scripts/sim/building_system.gd`).

## Special infected

Three types of infected are added to the ordinary infected (`data/zombies.json`). They arrive through `special` waves in sectors
2 to 5, and through the Endless Night schedule. On screen, a diamond with the name and distance marks them (the colossus adds
a health gauge); an arrow at the screen edge shows the nearest when it is out of view; the radio announces them with the
direction and distance. A special infected shot earns its base points, multiplied by the streak.

| | Colossus | Screamer | Alpha |
|---|---|---|---|
| Reference hit points (multiplied by those of the difficulty) | 780 | 34 | 290 |
| Speed (m/s) | 0.95 to 1.25 | 1.7 to 2.2 | 2.5 to 3.1 |
| Size | ×1.7 | ×0.97 | ×1.18 |
| Share of damage that gets through (25 mm / 40 mm / 105 mm) | 4% / 30% / 100% | 100% | 50% / 80% / 100% |
| Blows dealt to a door | ×4.5 | ×1 | ×2 |
| Base points | 300 | 90 | 160 |
| Special feature | only the 105 mm deals with it quickly; it breaks doors down | every 7 s it screams: infected within 170 m run 1.7 times faster for 5 s | leads a pack of 5 to 8 infected, 1.3 times faster; if it falls, the pack scatters for 4.5 s |

The screamer is fragile but makes everything else more dangerous: better to shoot it first. The alpha, half armored against the
25 mm, is dealt with by the 40 mm. A special wave is described like this, in a sector's `waves` list:

```json
{"t": 180, "type": "special", "zt": "colossus", "count": 1, "r_min": 175, "r_max": 450}
```

`zt` is `colossus`, `screamer` or `alpha`; `r_min` and `r_max` bound the distance from the orbit center (and stay inside the play zone: 450 m at most for special infected). Any wave (special or not)
can carry `"min_level": 1` (0 Recruit, 1 Veteran, 2 Nightmare): it then only exists from that difficulty. Current distribution:

| Sector | At all difficulties | Veteran and Nightmare only (`min_level` 1) |
|---|---|---|
| Latin Quarter | none (the learning sector) | none |
| Montmartre | screamer at 93 s and at 196 s | none |
| Les Halles | none | screamer at 74 s; alpha at 132 s and at 198 s |
| La Défense | none | screamer at 59 s; colossus at 116 s and at 249 s; alpha at 178 s |
| Stade de France | colossus at 74 s and at 214 s; screamer at 167 s; alpha at 282 s | none |

**Why not in Recruit in sectors 3 and 4.** These two sectors were already the tightest in Recruit for the test robot
(see "Balance"), and the specials took many victories away there: on the same 32 seeds, the robot won 44% of the games
of sector 3 without specials against 9% with, and 56% against 28% in sector 4. In sector 5 (72% against 62%) and in sector 2, the gap
was small: the specials stay there. **These measurements date from the old generated cities**; they were not redone on the
real maps, where the distribution above was simply kept. The measurement is that of a robot without anticipated aim, which
uses no support; a human player will probably do better, but nobody has played these levels. If beginners find
sectors 3 and 4 too easy without specials, just remove `min_level` in `data/mission_03.json` and `data/mission_04.json`.

The weapons are not adjusted against them at random: the armor (`armor`, three values for 25 mm, 40 mm and 105 mm) is in the
data file, along with the range and duration of the screams (`every_s`, `radius_m`, `frenzy_s`, `speed_mult`) and the size of the
packs (`pack`, `pack_speed`, `panic_s`).

## One-off supports

Four supports are bought at the workshop (SUPPORTS section, three levels each) and called over the radio with the keys **4 to 7**, on
the point aimed at that instant (`data/supports.json`). Each level sets the number of calls per mission and the delay between two calls. The bar
at the bottom of the screen shows the state of each bought support: READY, remaining delay, ACTIVE, DEPLETED. An impossible call (not bought,
no calls left, recharging, no street nearby for the decoy) is refused over the radio with the reason.

![The four supports called over the radio in Les Halles: barrage circle, infected circled in green by the drone, sound decoy, ammo drop](docs/appuis.png)

| Support | Key | Effect | Levels 1 / 2 / 3 |
|---|---|---|---|
| Howitzer barrage | 4 | a 105 mm salvo lands at random inside a circle around the aim point, 6 to 9.5 s after the call | 5 / 7 / 9 shells over a 48 / 54 / 60 m radius; 1 / 2 / 3 calls, 75 / 60 / 45 s delay |
| Reconnaissance drone | 5 | circles the infected of the zone and the buildings they target; the map shows its area | radius 350 / 450 / 550 m for 25 / 35 / 45 s; 1 / 2 / 3 calls, 60 / 50 / 40 s |
| Sound decoy | 6 | the street infected that are not at a door converge on the aim point | radius 260 / 340 / 420 m for 15 / 22 / 30 s; 1 / 2 / 3 calls, 50 / 45 / 40 s |
| Ammo drop | 7 | 4 s later, each weapon recovers a share of its capacity | 50 / 75 / 100%; 1 / 2 / 2 calls, 90 / 80 / 70 s |

The barrage's shells count neither among the shots fired nor in the accuracy; their eliminations are counted separately. The barrage does not
distinguish civilians: like any 105 mm shell, it counts as a blunder if it hits any. The three levels of a support cost
1,150 to 1,750 CR in all.

**No flare.** It was in the first list of ideas. It was replaced by the ammo drop:
thermal imaging gains nothing from illumination, the flare would have changed nothing about what you see.

## Mutators

Six rule variants are chosen before departure (**U** key at the briefing, then 1 to 6 to turn one on or off; three at
most at a time). Each multiplies the mission's XP and credit gains; the bonuses of several mutators multiply
(`data/mutators.json`, keys `bonus`, `excludes`, `effects`). They apply to the campaign and to Endless Night; the daily challenge
imposes its own. Grades and stars do not change.

| Mutator | Effect | Gains |
|---|---|---|
| Fog | heat is lost with distance: you must zoom in to see people | +12% |
| Radio failure | no more alerts or announced objectives; the tactical map no longer shows the infected or the attacked buildings | +20% |
| Fragile doors | doors give way twice as fast (incompatible with Armored doors) | +15% |
| Armored doors | doors hold twice as long (incompatible with Fragile doors) | −10% |
| Scarce ammo | reserves ×0.6 and regeneration ×0.5 | +15% |
| Runners | twice as many infected run (cap of 70%) | +12% |

## Daily challenge and Endless Night

These two modes open after the **first campaign victory** (`unlock_wins` in `data/modes.json`). They are reached with the **J** key
at the briefing, on the campaign map and at the debrief: **D** starts the daily challenge, **N** Endless Night; ← → change sector and
↑ ↓ (or 1 2 3) difficulty for Endless Night. They give neither stars nor campaign grades.

![Game modes page: daily challenge (local leaderboard, streak) and Endless Night (records), with a test profile](docs/modes.png)

**Daily challenge.** A date gives a scenario: the sector, the city seed, the wave seed and zero to two mutators are
drawn from the date alone (the machine's local date, text `png-daily-YYYY-MM-DD` hashed to 32 bits), in Veteran difficulty. All
players therefore have the same scenario on the same day, and each new attempt of the day replays the same one. The randomness of the waves has its own
generator, isolated from the rest of the game, so that the same waves arrive at the same times. It is not an identical replay:
spawn positions are measured from the orbit center and the buildings targeted by assaults depend on the state of the
game, so two attempts do not see exactly the same infected in the same places.

- Rewards: a bonus for the **first challenge completed** of the day (120 XP, 60 CR), plus, from the second consecutive day, 30 XP
  and 15 CR per streak day (7 days at most). The streak continues if you won the day before, otherwise it restarts at one.
- A **local leaderboard** keeps the ten best scores, lost games included, with the date, the sector and the grade. It is on
  this machine, in the profile: no score is sent over the Internet (the only network access is the update check, see "Updating the game") and nothing protects against cheating.
- A lost challenge earns a share of the gains like a lost mission (40% of XP, 50% of credits), with no bonus or streak.
- The daily challenge touches neither the stars nor the records of the campaign sectors.

**Endless Night** (endless mode). The chosen sector holds as long as you do not lose 60 civilians; waves are generated on the fly and
harden over time (`endless` in `data/modes.json`):

| Setting | Value |
|---|---|
| First wave | 25 s; interval between waves from 30 s to 14 s over 13 min |
| Wave headcount | from 7 to 30 infected over 16 min |
| Infected health | up to +100% over 25 min; share of runners from 20% to 50% |
| Assault on a building | every 3 waves from the 3rd |
| Already infested building | every 4 waves from the 4th |
| Metro entrance | every 3 waves from the 2nd (otherwise, a street wave) |
| Screamer / alpha / colossus | every 4 waves from the 4th / every 5 from the 6th / every 6 from the 8th (one more every four periods) |
| Objectives | those of the sector come back in 5-minute cycles |
| Grades | C, B, A, S thresholds: 3,000, 8,000, 15,000, 26,000 |

There is no victory: you play as long as possible, or hand the controls back to the crew (Esc then Enter) keeping your
score. Each wave held earns points (60 for the first, 15 more with each following wave). XP = 0.08 per point + 20 per
wave + 12 per minute; credits = 0.008 per point + 4 per wave + 3 per minute, before the difficulty, mutator and
crew multipliers; completed objectives add their usual bonuses. The game keeps, for each sector, the best score, the best
wave and the longest duration. Only open sectors can be chosen. The briefing's difficulty and mutators apply.

## Reading the crosshair

![25 mm crosshair at high zoom: scale in meters, caliber, laser rangefinder](docs/viseur_25mm.png)

- **Graduated arms**: one tick per "round" ground step (1, 2, 5, 10, 20, 50 m...) measured from the aim point,
  with the meters written on the right and top arms. The vertical arm accounts for perspective foreshortening:
  it is graduated in meters *on the ground*.
- **Circle**: the weapon's blast radius. Its frame depends on the weapon: bare circle for the 25 mm, corner brackets for the 40 mm,
  hollow square for the 105 mm howitzer.
- **Dotted circle**: dispersion of the shots at the measured distance (one standard deviation). At long range, the 25 mm
  spreads wider than its own blast radius.
- **Caliber** (top right of the reticle): "25 MM", "40 MM" or "105 MM", with the weapon's name and rate of fire.
- **Laser rangefinder** (bottom right): the slant distance to the point hit, updated every frame; the
  dot flashes at each measurement. Below: shell time of flight, elevation angle (depression of the line of sight) and dispersion in meters.
- **Ammunition** (top left): stock, gauge, and weapon state (READY, FIRING, RELOADING, OUT OF AMMO).
  For slow weapons, a red arc fills around the circle during the reload. In the weapon list (bottom left), a bar under each weapon that is
  reloading shows where it stands, even when you hold another weapon: switching weapon never waits for the previous one to reload.
- **Blast area** (bottom left): diameter of the area, number of infected and civilians it contains; a message
  flashes if civilians are in it. If the aim falls on a building: height, number of residents and of infected inside.
- **Heavy shells in flight** (40 mm and 105 mm): a diamond marks the point of impact, surrounded by the dotted blast radius,
  with the time left before impact.
- At the top left, the field also shows the width of ground covered by the image.

![105 mm howitzer: shell in flight, reload, blast area](docs/viseur_105mm_en_vol.png)

The crosshair remains readable in black-hot (dark ink ringed with white):

![Crosshair in black-hot](docs/viseur_noir_chaud.png)

## Sound and radio

All the sound is made by Python scripts (`tools/audio/`): the weapons are synthesized by calculation (no sound library), the radio voices
are synthesized (one bank per language) and then distorted. The files produced are in `audio/` (about 23 MB, of which 2.3 MB of sound effects)
and the game reads them at startup: the radio loads the bank of the current language. No impact or collapse sound is played: at more
than 2,500 m of altitude, you would not hear them.

**Weapons** (settings in the `sfx` block of each weapon in `data/weapons.json`):

- **25 mm GAU-12**: 30 rounds per second. A short spin-up, then a seamless one-second loop while the trigger is held, then the tail of
  the last detonation. A burst = a continuous sound at the weapon's real rate of fire.
- **40 mm Bofors**: one shot per shell (3 variants, pitch and level slightly randomized), then the breech clack 0.3 s later.
- **105 mm M102**: one shot per shell (2 variants), then, timed on the reload, case ejection, loading and breech locking.
- **Weapon selector** (3 variants) and **dry click** when out of ammunition.
- **Engines**: the purr of four turboprops in an 8 s loop, very discreet (Ambience bus at −17 dB).

**Radio** (lines in `data/radio_script.json`, logic in `scripts/core/radio.gd`):

- **Three speakers**: LUTÈCE (the directing station, a high "encrypted"-sounding voice), NOCTURNE 2-1 (the aircraft, a nasal mid-range
  cockpit-intercom voice) and GUNNER (a deep voice muffled by the oxygen mask). They speak in the language of the game: **one voice bank per language**,
  in `audio/radio/<code>/` (see below).
- When the game asks for it (new group of infected, assault on or intrusion into a building, door forced, civilians hit, building
  destroyed, loss thresholds, end of mission...), the radio composes an **exchange**: the station announces the new objective with the
  **number, the direction (8 points) and the distance** measured from the aim point ("North-east of your aim, seven hundred meters"), the aircraft
  acknowledges, the gunner confirms. Frequent events have several variants, never the same one twice in a row.
- **Queue**: alerts go before ordinary news, a line that has become too old is dropped, an emergency (priority higher by at least 3) cuts the
  current exchange after the sentence being spoken, and repetitive messages have a guard delay. While a voice speaks, the engine and the weapons
  drop by a few decibels to keep the voices understandable.
- **"Not normal" voices**: synthetic voices (Piper) whose pitch is shifted, passed through a band vocoder (robot timbre), limited to the telephone
  band, saturated, crushed to 7-8 bits, with link hiss, micro-dropouts and crackles; a push-to-talk click at the start and end of each sentence; a
  background noise specific to each radio (hiss and whistle of the link, 400 Hz hum of the intercom, breathing in the mask).
- Each bank holds 425 short sentences (4 to 6 MB, 8 kHz, 8 bits) synthesized once and **assembled on the fly**: the numbers, directions, distances
  and durations are interchangeable pieces. The script has 47 event types; the explanations of losses (lost building to raze, door attacked,
  civilians eaten in a building or in the street, lost building razed), the special infected (announcement of the colossus, the screamer and the alpha,
  and of their fall), the support calls, the Endless Night waves, the station failure (mutator) and the end of the patrol are part of it.
- The radio log displays the text of each sentence at the moment it is spoken. Without sound (`--nosound`) or without a bank for the language,
  the messages are only displayed. The lines of the infection hotspot have a voice in no language: text only.

Keys: **N** mutes or restores all the sound, **V** mutes the radio voices while keeping the weapons.

**One voice bank per language.** `audio/radio/fr|en|es|ru|de/` contains `voices.wav` (all the sentences one after the other, mono 8-bit WAV at 8 kHz: the
telephone band is enough, and the link hiss masks the quantization) and `voices.json` (the key of each sentence → start and length in samples, the voice of each
speaker, the text spoken). The keys are those of the French text (`base|Nouveau groupe d'infectés.`): the same key designates the same sentence in the five banks,
and `tests/sim_test.gd --lot12` checks that each bank covers the whole script. The game reads them with `AudioStreamWAV.load_from_file` ("keep" importer: no import).

- **Spoken text.** In French, it is the script's (`spoken text|displayed text`). In the other languages, it is the translation of the displayed text (`data/lang/<code>.json`, key `t`), unless
  the `voice` section of the table does better: `voice.tts` (spoken text written by hand, for example a number spelled out: "Je passe au cent cinq" becomes
  "Switching to the one-oh-five") and `voice.pron` (spelling read for a word: "Lutèce" becomes "Lutess" in English, "Лютеция" is written in Cyrillic in Russian).
  The numbers of the slots (1 to 2,500) are spelled out by `tools/audio/numwords.py`, agreed as the template requires ("veintiún civiles",
  "oleada veintiuna", "одна" and "две", "ein" and "eins"). `tools/audio/radio_text.py` prepares these texts; `tools/i18n/check.py` checks that every sentence of the script has one,
  with no digit and no letter of another alphabet.
- **Voice of each language** (Piper models of version v0.0.2, see `LANGS` in `make_voices.py`):

| Language | Lutèce | Nocturne 2-1 | Gunner |
|---|---|---|---|
| French | `fr-siwis-medium` | `fr-gilles-low` | `fr-gilles-low`, deeper |
| English | `en-us-libritts-high`, speaker 64 | speaker 8 | speaker 216, deeper |
| Spanish | `es-carlfm-x-low`, raised | `es-carlfm-x-low` | `es-carlfm-x-low`, deeper |
| Russian | `ru-irinia-medium` | the same, lowered by 7 semitones | lowered by 10 semitones |
| German | `de-eva_k-x-low` | `de-thorsten-low` | `de-thorsten-low`, deeper |

  Spanish has only one reliable voice among those Piper offers (the two others, `es-mls_*`, mumble on one sentence in five): the three radios are told apart
  by pitch and by processing, not by timbre.

**Regenerate or modify the sound** (Python 3; the seeds are fixed, the result is the same from one run to the next on a given machine):

```bash
pip install numpy scipy matplotlib piper-tts
python3 tools/audio/make_sfx.py                    # weapons, engines, clicks: a few seconds
python3 tools/audio/make_voices.py                 # the five banks, one after the other: about an hour without a graphics card (10 to 12 minutes per language,
                                                   # measured on four cores); downloads about 430 MB of voice models into tools/audio/models/ (or --models FOLDER)
python3 tools/audio/make_voices.py --lang en,de    # only these languages; to go faster, start one process per language (they share nothing)
python3 tools/audio/make_voices.py --check /tmp/check      # + spectrograms and intelligibility indicator
python3 tools/audio/make_voices.py --reuse         # after adding lines: only synthesizes the missing sentences,
                                                   # the others stay identical to the byte
python3 tools/audio/make_voices.py --lang ru --reuse --redo "base|Beau tir."   # redoes one given sentence
```

Do not use Python's `-I` option: the scripts import `dsp.py`, located next to them.
To change what the radio says, edit `data/radio_script.json` (speakers, priorities, delays, variants;
an atom `"voice|display"` makes the first text spoken and the second displayed; `{dir}`, `{dist}`, `{n}` and `{civ}` are
inserted values; the objectives add `{w}` and `{v}`: duration, civilians, infected, group size), translate the text in the four tables
(`sync.py`, `check.py`), then run `make_voices.py --reuse` again. The character of each radio (pitch, distortion, noise) is set
in `PROFILES` of `tools/audio/make_voices.py`, the voice of each language, its rate and its pitch in `LANGS`, the bus levels and the attenuation during voices in `scripts/core/sound.gd`.
Piper sometimes adds a silence and then some mumbling behind an isolated word: the script tries up to five takes, keeps the first whose speech duration is plausible
(`plausible` in `LANGS`) and cuts what follows; it lets the pauses of punctuation (comma, colon) through and reports the failures (`ÉCHEC`).

**Checking the sound without a sound card**: the autopilot plays a sequence of weapons and radio requests, prints the
timeline and records the final mix.

```bash
godot --headless --path . -- --autopilot=sound --audio-log --audio-record=/tmp/mix.wav
# other options: --audio-seconds=60 (quits after 60 s), --nosound
```

**Voice credits and licenses.** The voices are models of [Piper](https://github.com/rhasspy/piper) (a tool used to make the files,
outside the game, models of version v0.0.2), each with the license of its training set:
`fr-siwis-medium` (SIWIS database of the University of Edinburgh, **CC BY 4.0**: you must cite the source if you distribute the game with these voices),
`fr-gilles-low` (CC0), `en-us-libritts-high` (LibriTTS, **CC BY 4.0**), `es-carlfm-x-low` (public domain), `ru-irinia-medium` (Irina voice of RHVoice, card: "GPLv2"),
`de-eva_k-x-low` (M-AILABS, card: "see URL") and `de-thorsten-low` (CC0). Piper is under the GPL-3.0 license; it is not embedded in the game.
**Three points must be checked before any commercial distribution**: the real license of the Russian voice (RHVoice), the two voices fine-tuned from the English "Ryan" voice
(`fr-gilles-low`, `de-thorsten-low`, whose starting set is CC BY-NC-SA 4.0), and the M-AILABS license. The details and the attributions are in `THIRD_PARTY_NOTICES.md`.

## Settings

Everything can be set without touching the code:

- `data/weapons.json`: rate of fire, field, dispersion, blast radius, damage, ammunition, regeneration, and for the crosshair
  `label` (short name), `caliber_mm` (displayed caliber) and `reticle` (`circle`, `brackets` or `square`), then `sfx`
  (the weapon's sounds: `burst` or `single` mode, samples, gain in dB, reload sounds timed in seconds).
- `data/radio_script.json`: the radio (see "Sound and radio").
- `data/lang/<code>.json` and `data/lang/schema.json`: the translations (see "Languages"); any new or modified text, in the code or in these data files, must be translated there
  (`python3 tools/i18n/check.py` fails otherwise). `settings.lang` and `settings.update_check` of the profile: chosen language and update check at launch.
- `data/scoring.json`: the scoring scale (see "Score, streaks, stars and grades").
- `data/progression.json`, `data/upgrades.json`, `data/medals.json`, `data/cosmetics.json`: grades, XP and credit rules,
  workshop, medals and cosmetics (see "Progression, workshop and medals").
- `data/campaign.json` and `data/difficulty.json`: the campaign sectors and the difficulty levels (see "Campaign, sectors and difficulties").
- `lock` (0 or 1) in each level of `data/difficulty.json`: red squares on hidden infected and guided shots (1 in Recruit and in Veteran, 0 in Nightmare;
  constants at the top of `scripts/core/lock.gd` and of `_draw_locks` in `scripts/ui/hud.gd`).
- `assist` (0 to 1) in each level of `data/difficulty.json`: strength of the assisted aim (1 in Recruit, 0 elsewhere). The constants of the priority are at the top of
  `scripts/sim/priority.gd`, those of the magnet at the top of `scripts/core/assist.gd`; the text size is saved in the profile (`settings.text`, 0 to 2).
- `data/zombies.json`, `data/supports.json`, `data/mutators.json` and `data/modes.json`: special infected, supports, mutators, daily challenge
  and Endless Night (see "Special infected", "One-off supports", "Mutators" and "Daily challenge and Endless Night").
- `data/mission_01.json` to `data/mission_05.json` (one file per sector): the city (`city`: seed, size, style), duration,
  loss threshold, orbit (radius 800 to 1,200 m, altitude 2,500 to 3,000 m, speed 78 to 90 m/s depending on the sector: a more vertical orbit
  shows the bottom of narrow streets), event speed, the list of waves
  (`streets`, `breach`, `assault`, `metro`, `special`), the rules (`rules`: infected hit points, share of runners, door
  resistance...), the main objective (`primary`), the objectives (`objectives`, `max_active_objectives`), the grade thresholds
  (`score_targets`) and the star conditions (`stars`). Since lot 8: `zone` (`cx`, `cz`, `radius_m`: the playable disc; without this key, the whole map)
  and, in `rules`, `seek_ratio` (share of the infected that look for a door, 0.3; 1 if the rule is missing), `amb_target` (street civilians permanently present),
  `amb_spawn_s` (seconds between two exits from buildings), `amb_fear_m` (distance at which a civilian sees an infected and flees) and `amb_chase_m` (distance at
  which an infected chases a civilian). Since lot 10: `amb_follow_m` (distance up to which an infected follows its civilian, `amb_chase_m` × 2.5 if the rule is missing),
  `amb_chase_s` (maximum duration of a chase, 12 s if the rule is missing) and `amb_lost_weight` (share of a loss that a street civilian weighs in the threshold and in the score, from 0 to 1; 1 if the rule is missing).

Wave types:

- `streets`: `count` zombies in the streets of a ring around the orbit, scattered (one per street segment, at least 6 m from each other, in groups of 12 around the same spawn point); before lot 10, they arrived in clusters of 3 to 6 on the same street.
- `assault`: a group of zombies arrives at the door of a building, whose siege is already partly advanced.
- `breach`: a building is already infested.
- `metro`: a group of `count` infected comes out of a metro entrance of the zone, chosen between `r_min` and `r_max` from the orbit center, and wanders together in the streets; the radio reports it.
- `special`: a special infected (`zt`: `colossus`, `screamer` or `alpha`, `count`, `r_min`, `r_max`); see "Special infected".

Any wave may carry `"min_level"` (0 Recruit, 1 Veteran, 2 Nightmare): it is removed from the lower difficulties.

On loading, `scripts/meta/defs.gd` only checks that each file exists and can be read (otherwise the game stops with a message).
The consistency of the values (known identifiers, well-formed medal conditions, durations and numbers that the radio can pronounce,
increasing thresholds, valid waves) is checked by the tests: run them again after any change to the data
(`godot --headless --path . -s tests/sim_test.gd`).

**Balancing.** The figures come from a simple test robot (`tests/sim_test.gd`): it aims at the densest visible cluster or at the most
threatened building without anticipating the movement of the targets, chooses the weapon that suits the special infected, razes a building
when the RAZE advice is YES (the player's rule, see "Understanding the losses") and uses neither supports nor designator. **It ignores the
red squares and the guided shells**: it aims by itself at what it sees. How it compares to a human is unknown, since nobody has
played these levels. Each cell gives the number of wins out of 32 games (seeds 9000 + 31·i: `--bots=32 --seed0=9000`) and the average
duration of a game (a win counts for the moment it is declared, at dawn or earlier when no infected is detected any more;
a defeat for the moment of the defeat). Measures of November 26, 2026 (**before lot 10, which shortens games by 2 minutes: its measures are in "Shorter games… (lot 10)"**), **on the real maps, with the 600 m zone, the wandering infected
and the street civilians of lot 8**; in parentheses, the wins of the same robot on the same seeds on November 25, before lot 8:

| Sector | Recruit | Veteran | Nightmare |
|---|---|---|---|
| Latin Quarter | 32 / 32 · 395 s (31) | 32 / 32 · 398 s (31) | 32 / 32 · 403 s (6) |
| Montmartre | 32 / 32 · 389 s (30) | 32 / 32 · 395 s (23) | 31 / 32 · 401 s (3) |
| Les Halles | 32 / 32 · 398 s (32) | 32 / 32 · 403 s (28) | 29 / 32 · 400 s (0) |
| La Défense | 30 / 32 · 436 s (26) | 24 / 32 · 421 s (13) | 11 / 32 · 317 s (4) |
| Stade de France | 32 / 32 · 459 s (28) | 32 / 32 · 462 s (17) | 24 / 32 · 453 s (4) |

Civilians lost per game, on average over the same 32 games (building civilians and street civilians; in parentheses, the defeat threshold of the level, beyond which the sector falls):

| Sector | Recruit | Veteran | Nightmare |
|---|---|---|---|
| Latin Quarter | 9.0 (88) | 11.8 (74) | 22.3 (55) |
| Montmartre | 9.7 (83) | 14.2 (70) | 25.6 (52) |
| Les Halles | 20.1 (112) | 25.0 (94) | 48.8 (70) |
| La Défense | 65.9 (128) | 78.8 (108) | 73.4 (80) |
| Stade de France | 11.0 (136) | 14.8 (115) | 36.7 (85) |

Before the easing of November 24 and with the former generated cities, the same robot won 44 to 91% of the games in Recruit, 0 to
19% in Veteran and never in Nightmare. For reference, a player who does nothing loses a sector in 218 to 334 s in Veteran (`--idle` option; **195 to 270 s
since lot 10, which shortens games by 2 minutes: see its measures above**; 174 to 251 s on November 25, before lot 8; 163 to 233 s on November 24; 107 to 148 s before the easing). To remember:

- **Third feedback (November 26): "it is better but not enough".** The robot now wins **all its games in Recruit and in
  Veteran in four sectors out of five** (at La Défense: 30 and 24 out of 32), against 26 to 32 out of 32 in Recruit and 13 to 31 in Veteran on
  November 25: **the game is clearly easier**, and this is not the effect of the red squares or the guided shells, which the robot does not use. I did not
  isolate the share of each change of lot 8. The only test that isolates one (Nightmare, Latin Quarter, 16 games): making all the infected look for a door
  (instead of 3 in 10) does not make it harder (14 wins out of 16, against 16 out of 16 with 3 in 10 for the same seeds), which leaves the other changes
  as possible explanations, without proof: the smaller zone (closer and denser targets, a shell hits more of them), the infected that wander
  instead of forcing doors, the street civilians that act as bait. In Recruit and in Veteran, the average losses are under 30% of the threshold
  (second table), except at La Défense (51% and 73%). What this gives for a human is unknown.
- **Nightmare is no longer hard for the robot**: 32, 31, 29, 11 and 24 wins out of 32 (Latin Quarter, Montmartre, Les Halles,
  La Défense, Stade de France) against 6, 3, 0, 4 and 4 on November 25. I did not harden it, the request going the other way. A tuning test
  on a working copy, not kept in the project (Latin Quarter, 16 games per test, same seeds), shows that a simple multiplier is not enough:
  with 1.6 to 2 times more infected and a loss threshold reduced by 25 to 40%, the robot still wins 7 to 9 games out of 16 there. To harden it, the keys
  are `waves`, `start`, `lost` and `hp` of the "nightmare" level of `data/difficulty.json`, but `_test_campaign` assumes that Nightmare is the mission
  as written (multipliers at 1, quota of 55 losses in sector 1): it will have to be adapted.
- **What the tests require.** From 16 games (`--bots=16`), the robot must win at least one game and lose civilians ("the mission has
  stakes"); the former "the mission is not trivial" (at least one defeat) was removed: it would have failed without any code being at fault. Below
  (from 4 to 15 games): a win, or a game held for 70% of the time. The other cells are benchmarks, not goals.
- **Before lot 8 (November 25)**, the robot almost always won in Recruit (81 to 100% of the games depending on the sector), most often in
  Veteran except at La Défense (41%) and at the Stade de France (53%), and rarely in Nightmare (0 to 19%).
- **Second feedback (November 25): "still too hard, I lose civilians without understanding why".** The robot does not read the screen:
  the losses banner, the RAZE advice, the explanations over the radio and the detail of the report, which are the bulk of what was added,
  have no effect on its results, and nothing says they will be enough for a human. What changes for it: the slower meals, the respite and
  the razing rule. On the same seeds, it wins in Veteran 31, 23, 28, 13 and 17 games (Latin Quarter, Montmartre, Les Halles,
  La Défense, Stade de France) against 29, 19, 25, 10 and 17 on November 24, and in Recruit 31, 30, 32, 26 and 28 against 32, 29, 31, 21 and 25:
  a small gain, of the same order as the noise of a measure over 32 games (two to three wins). Nightmare, unchanged, is about
  where it was: 6, 3, 0, 4 and 4 wins against 9, 5, 0, 5 and 3.
- **Why the levels were eased (November 2026).** The feedback was "a bit too hard". On the real maps, which are
  denser, the robot almost no longer won (in Recruit: 1 game out of 16 at Montmartre, 0 out of 16 at Les Halles). What was measured, one
  lever at a time on the same seeds: (1) buildings 20 m high along streets 8 to 15 m wide mask the shots; a more vertical orbit
  (radius 800 to 1,200 m, altitude 2,500 to 3,000 m instead of 1,300 to 1,700 m and 2,000 to 2,400 m) takes Montmartre
  from 1 to 9 wins out of 16 in Recruit, on its own; (2) the doors are a few meters from the street, the infected reach them almost
  immediately: sturdier doors; (3) strikes on a building cost civilians: collateral damage counts only
  partly in the loss threshold; (4) the Stadium's stands (240, 240, 160 and 160 civilians) made the sector fall as soon as
  an assault forced one: they now have 100, 100, 70 and 70 civilians, sturdier doors, and the service ring is at 28 m (instead of
  13 m) so that the shadow of the stands no longer hides the doors. With, in addition, waves reduced by 10% and a threshold of 85 civilians, the Stadium
  goes from 28% to 53% of wins in Veteran.
  Tried then abandoned: reducing the height of the towers for the shots (no effect at La Défense) and making the towers more fragile.
- La Défense remains the hardest sector of the campaign. From the robot's traces, it loses there on buildings of 12 to 26 infested civilians
  that it cannot save other than by destroying them; the waves were reduced by 15% there and the threshold raised to 80 civilians.
  It wins 24 games out of 32 there in Veteran since lot 8 (13 on November 25), 30 in Recruit and 11 in Nightmare; it loses there on average 79 civilians per
  game in Veteran for a threshold of 108.
- The robot only sees what the real camera sees: within the 600 m zone of each sector, 78 to 97% of the streets and 29 to 49% of the doors
  are visible from the orbit on average (`--vis` option, measure of November 26; 76 to 96% and 30 to 44% over 800 m around the orbit center on November 25). The special infected were not measured again on the real maps (on the former
  cities, they cost 4 to 8% of average duration in Veteran and made the wins in Recruit fall in sectors 3 and 4, hence the
  `min_level` field, see "Special infected").
- The grade thresholds of each sector (`score_targets`; 3,000 / 5,500 / 8,500 / 12,000 in the Latin Quarter) were estimated **with this
  robot only**: in the Latin Quarter in Veteran, a robot win most often gives a B (24 wins out of 32; 5 A, 2 C, 1 D; 2.8 stars
  on average on November 26 against 2 before lot 8). They are to be tuned with real players.
- To measure a change: `godot --headless --path . -s tests/sim_test.gd -- --botsonly --bots=32 --sector=mission_03
  --level=recruit --seed0=9000`, keeping the same seeds (`--seed0`) to compare two versions of a sector, and at least 32
  games: at 16 games the standard deviation of a win rate exceeds 10 points. A game of 32 robots takes 2 to 4 minutes on two cores.

## Code organization

```
project.godot            Godot project (Compatibility renderer, 1280x720)
scenes/main.tscn         single scene, everything is built by the code
data/cities/             the five real maps (pnc-city-2 format)
data/                    weapons, radio, score, progression, workshop, medals, cosmetics, campaign (campaign.json), difficulties
                         (difficulty.json), special infected (zombies.json), supports (supports.json), mutators (mutators.json),
                         daily challenge and Endless Night (modes.json), strategic sites (sensitive.json) and one mission per sector
                         (mission_01.json to mission_05.json, with their infection hotspot: key boss)
data/lang/               translations (en.json, es.json, ru.json, de.json) and schema.json (text keys of the data files)
audio/                   weapon sounds (sfx/) and radio voice banks (radio/fr, en, es, ru, de), produced by tools/audio/
docs/                    screenshots illustrating this file (produced by the autopilot and the test bench)
tools/city/              converter of the real maps: make_city.py, landmarks.py, rezone.py (evacuation points and metro entrances in the playing zone),
                         sensitive.py (strategic sites: makes data/sensitive.json), README.md
                         (development tools, not read by the game)
tools/audio/             generators: make_sfx.py, make_voices.py, dsp.py, radio_text.py (spoken texts), numwords.py (numbers spelled out, five languages)
                         (development tools, not read by the game)
tools/i18n/              extract.py (texts to translate), sync.py (updates the tables), check.py (checks the tables and the texts spoken by the radio, run by the build)
shaders/                 thermal rendering: ground, buildings, characters, explosion particles (fragments, sparks,
                         smoke, fireball), tracers, post-processing
scripts/main.gd          assembly, game states, inputs (including the pause Q key: quit_mission)
scripts/ctx.gd           shared context (no autoload)
scripts/world/           city: data (pnc-city-1 and 2 formats), fallback generator (five styles: latin, montmartre, halles, defense, stade),
                         road graph, rendering,
                         character mesh (human_mesh.gd: 13 bones, accessories)
scripts/sim/             simulation: buildings, crowd (including the special infected and the sound decoy), director (waves, rules,
                         Endless Night schedule, infection hotspot), priority of the moment (priority.gd: what to do now),
                         sensitive.gd (reading the strategic sites)
scripts/meta/            score.gd (points, streaks, stars, grades), objectives.gd (objectives), defs.gd (loading and validation of the
                         progression and campaign data), profile.gd (profile: XP, grades, credits, workshop, medals,
                         cosmetics, records per sector, saving), upgrades.gd (effects of the upgrades: modified weapons and
                         "mod" settings), campaign.gd (unlocking sectors, choice of sector and difficulty, copy of the
                         mission transformed by the difficulty), mutators.gd (mutators: mission, weapons, gains), daily.gd (daily
                         challenge: scenario drawn from the date, streak), updater.gd (update from the GitHub Releases)
scripts/core/lang.gd     languages: choice at startup, Lang.t, Lang.n (plurals), Lang.data (data), numbers and dates, folder of the voice bank (voice_dir)
scripts/core/            gunship, weapons and shells, effects (fx.gd) and stateless particles (particle_set.gd),
                         sound (sound.gd: buses, weapons, engines, recording) and radio (radio.gd: queue, exchanges),
                         predictor.gd (shot predictor), designator.gd (laser designator), supports.gd (supports: barrage, drone,
                         decoy, drop), assist.gd (Recruit's assisted aim), lock.gd (hidden infected: red squares and guided shells)
scripts/ui/hud.gd        graduated reticle, rangefinder, counters, map, radio, objective markers
scripts/ui/screens.gd    briefing (crew map), help, pause, debrief (3 pages), built with Godot controls
scripts/ui/hangar.gd     workshop: upgrades, medals, customization
scripts/ui/campaign_view.gd  campaign map: sectors, stars, sector sheet, choice of difficulty
scripts/ui/mutators_view.gd  mutators screen (U key at the briefing)
scripts/ui/modes_view.gd     daily challenge and Endless Night screen (J key)
scripts/ui/lang_view.gd      language choice screen (L key)
scripts/ui/update_view.gd    "Update" screen (G key at the briefing)
scripts/ui/ui_kit.gd     theme, stars, result icons, buttons, badges, medals, XP bar, previews of reticles and voices
scripts/dev/autopilot.gd autopilot for screenshots and tests
tests/sim_test.gd        logic tests without display
tests/viewer.gd          character test bench: sheets of walk, run, variety, states, full turn
scripts/dev/export_check.gd  check of an export: data, sounds and shaders present in the package (run by the build)
export_presets.cfg       export presets for Windows, Linux and macOS (version, icon, file filters)
.github/workflows/       build at GitHub: tests, exports, .deb, .dmg, Release on tag (+ actions/setup-godot)
tools/release/           build_deb.sh: assembles the Debian package
packaging/               package files: stryge.desktop (Linux), LISEZMOI.txt (.dmg image)
LICENSE, THIRD_PARTY_NOTICES.md  MIT license of the project; licenses of the data and third-party components
```

The simulation is separated from the display: the tests run without rendering.

## Characters and explosions: principle

- **Characters.** A single humanoid model of about 450 triangles, drawn in a single call for the whole crowd
  (up to 1,024 characters). The skeleton is animated by the shader (walk or run depending on the real speed,
  limp, door siege, meal, fall, getting back up): no animation is computed by the processor.
  Each character has its own size, gait and phase offset.
- **Tints.** The 3D rendering encodes the character's type in the color channels; the post-processing decodes it and
  applies the tint, including in the glow, so that a zombie remains spottable even in the middle of a fire.
- **Explosions.** Fragments, sparks, puffs of dust and smoke are "stateless" particles: their position
  is recomputed at each frame by the shader from their birth date, with no per-particle cost on the
  processor side. The fragments bounce twice on the ground, cool down and disappear; the smoke is carried
  by the wind and rises with the heat. A destroyed building sags while leaning, raises a cloud of dust,
  then leaves irregular rubble sprinkled with embers that die out in about a minute.

## City formats `pnc-city-1` and `pnc-city-2`

Coordinates in meters, X toward the east, Z toward the south, origin at the center of the sector (2,400 m on a side for the five sectors; the game only plays the
600 m radius disc of the mission's `zone` key).

**`pnc-city-1`** (generated cities, or hand-made file):

```json
{
  "format": "pnc-city-1",
  "nodes":     [[x, z], ...],
  "edges":     [[a, b, width, class], ...],
  "buildings": [[cx, cz, width, depth, yaw, height, residents], ...],
  "areas":     [["park" | "water" | "evac", x0, z0, x1, z1], ...],
  "evac_nodes": [node indices]
}
```

The doors of the buildings are computed on loading (nearest street). The buildings are **oriented rectangles**: polygonal
outlines are not handled. To write the file of a generated city: `CityData.save_json(path)` (see
`scripts/world/city_data.gd`).

**`pnc-city-2`** (real maps, `data/cities/*.json`, produced by `tools/city/make_city.py`) adds:

- `edges`: `[a, b, width, class, flags]`, class 0 street, 1 boulevard, 2 path without sidewalk; bit 0 of the flags marks a bridge;
- `mesh.water` and `mesh.park`: `{"v": [x, z, ...], "i": [triangle indices]}`, free-form bodies of water and parks (the Seine,
  its islands, the Luxembourg garden), triangulated in advance;
- `doors`: for each building `[segment, x, z]`, the precomputed door (the game deduces the position along the segment);
  the buildings whose door would be more than 38 m from a street, or badly connected to the street, have no residents;
- `places`: `[{"n": name, "x", "z", "k": kind, "r": radius}]`, the names displayed under the aim and on the minimap;
- `metro_nodes` (8 entrances, in the playing zone) and `meta` (name, origin in longitude / latitude, sources and licenses, `metro_names`: the name of the station of each
  entrance, empty for a simple intersection, and `zone`). The 9 `evac_nodes` form a 3 × 3 grid tightened around the center of the zone. Both lists are
  produced by `tools/city/rezone.py` (see "Reduced zone, per-weapon reload, hidden infected, metro and streets").

## Real maps of Paris

The five files `data/cities/{quartier_latin,montmartre,halles,defense,stade}.json` are made by `tools/city/` from
three **third-party** data sources (extracts hosted on GitHub, read in read-only mode):

| Data | Origin | License |
|---|---|---|
| Buildings (footprints, heights), monuments, water | IGN, BD TOPO (extract `nave20/foundry-wod-control-room`) | Licence Ouverte 2.0 |
| Streets, bridges, parks, water (Paris and La Défense) | OpenStreetMap (extract `kik0s/paris-map-template`) | ODbL: © OpenStreetMap contributors |
| Metro stations (lines 1 to 6 and 14, 2016 data) | extract `atom-84/fluctuat-nec-mergitur-d3` | no license in the repository: only the positions of the stations are used |

**Attribution to keep if you redistribute the game**: "Data: IGN BD TOPO (Licence Ouverte 2.0); © OpenStreetMap
contributors (ODbL)". The derived JSON files contain this notice (`meta.sources`). Exact commits, regeneration procedure
(`python3 tools/city/make_city.py`) and details of the conversion: `tools/city/README.md`. The licenses were not checked
beyond what these repositories state: to be verified before any public distribution.

![Recognizable landmarks on the five maps (white-hot, cropped without the interface): Notre-Dame, Luxembourg garden, Île Saint-Louis, Montmartre cemetery, Grande Arche, Stade de France](docs/lieux_paris.png)

The name of the aimed place is displayed under the aim and on the minimap (`places` scenario of the autopilot: one shot per landmark).

**What the conversion approximates or invents**

- The buildings are oriented rectangles (a complex outline becomes several rectangles), with flat roofs, with the height of
  the BD TOPO.
- The streets come from OpenStreetMap in Paris and at La Défense; **at the Stade de France and on the edges of La Défense they are
  deduced from the gaps between buildings** and are not the real streets. A service ring is added around the stands.
- The residents are computed from the area and the number of floors, then tuned per sector for balance: they are game
  values. The stands of the Stade de France have 100, 100, 70 and 70 residents (game setting, not the real capacity).
- The place names (`tools/city/landmarks.py`) are written by hand; a name is kept only if real data exists at that spot.
- The 9 evacuation points and the 8 metro entrances of each sector are placed by `tools/city/rezone.py` in the playing zone (600 m disc). The entrances are
  real stations of lines 1 to 6 and 14 when the zone contains some (Les Halles: all 8; Latin Quarter: 4; Montmartre: 2; La Défense: 2; Stade de France: none),
  completed by plain intersections: they are game markers, not a metro map. The evacuation points are a game grid, not real evacuation places.
- The terrain is not modeled: the ground is flat (Montmartre included).
- Railways and vegetation are not represented (only parks and water are).

**Extending to other districts** requires the same sources (the OpenStreetMap extract used only covers inner Paris and La
Défense): add an entry to `CFG` and to `landmarks.py`, regenerate, then create a mission with `"city": {"file": "name"}`.

## Tests and development tools

```bash
# logic tests (city, doors, ballistics, zombie walk, score, objectives, profile, workshop, medals,
# sensors, radio voices, campaign and difficulties, cities of each sector, mutators, special infected, supports, daily challenge,
# Endless Night, robot games; about one minute for --bots=8)
godot --headless --path . -s tests/sim_test.gd -- --bots=8
#   options: --bots=N (robot games; 16 or more to judge the balance), --noobj (robot without objectives, for comparison)
#            --sector=mission_03 and --level=recruit|veteran|nightmare (sector and difficulty of the robot games; Montmartre
#            in Veteran by default), --botsonly (only plays the robot games, without the rest of the tests), --bottrace (one line
#            per game: duration, losses, score), --mfile=path.json (a working mission in place of the sector's),
#            --seed0=N (first seed of the robot games, 1914 by default; the following ones are deduced from it: useful to
#            compare two versions of a sector on the same seeds), --lot5 (only runs the tests of the mutators, special
#            infected, supports, daily challenge and Endless Night), --lot6 (only runs the tests of the
#            readable losses and of the "raze" advice), --lot7 (only runs the tests of the urgent priority, the red building,
#            the Recruit's assisted aim and the text size), --lot8 (only runs the tests of the reduced zone, per-weapon reload,
#            metro groups, street civilians and red squares), --probe8 (measures without a verdict: the crowd of the --sector sector over
#            --secs seconds, with a count every 10 s), --lot9 (only runs the tests of the strategic sites, the infection hotspot and the
#            Recruit with half as many infected), --lot10 (only runs the tests of the shorter games, scattered waves, fleeing street civilians
#            and the infected that follow them), --lot11 (only runs the tests of the languages and of the update: translation tables, plurals,
#            version numbers, simulated GitHub Release, downloaded and replaced files, without network), --lot12 (only runs the tests of the radio voices in the five languages:
#            voice banks, assembly of the exchanges, spoken texts; and of the pause Q key)
#   measures, without tests: --vis (share of the streets and doors visible from the orbit, per sector) and --idle (time a
#            sector takes to fall if the player does nothing, over six seeds)
# example: balancing La Défense in Nightmare
godot --headless --path . -s tests/sim_test.gd -- --botsonly --bots=16 --sector=mission_04 --level=nightmare

# translations: check of the four tables (exit code 1 on error), then synchronization after a text change
python3 tools/i18n/check.py
python3 tools/i18n/sync.py

# character pose sheets (walk, run, zombies, variety, states, full turn), as PNG
xvfb-run -a -s "-screen 0 1280x720x24" godot --path . \
  --rendering-driver opengl3 --rendering-method gl_compatibility -s tests/viewer.gd -- \
  --out=/tmp/humans --sheet=all        # or gait, variety, states, turn; --color=1 keeps the green / orange marking

# screenshots without a physical screen (Xvfb)
xvfb-run -a -s "-screen 0 1280x720x24" godot --path . \
  --rendering-driver opengl3 --rendering-method gl_compatibility -- \
  --autopilot=demo --out=/tmp/pnc_shots
```

Autopilot scenarios: `demo` (overview, burst, strike, collapse), `humans` (close-ups of the
characters: walk, run, door siege, meal, fall, getting back up; former name `people`), `blast` (a
25 mm burst, a 40 mm shell, a 105 mm shell then a collapse, in slow motion, with successive screenshots),
`reticle` (the crosshair of each weapon in white-hot and black-hot, shells in flight, aiming at a building),
`advice` (three threatened buildings — lost, to defend, door attacked —, labels, screen-edge arrow, losses banner, lost building
razed then a building that was still holding razed, help page: one shot per step),
`screens` (briefing, help, pause, black-hot, defeat; also writes the size of the briefing panel and reports whether it exceeds the 720 px window: the briefing shrinks by itself if it is too tall, as at La Défense), `breach` (infested building then strike),
`sound` (weapons, radio orders and dry clicks, with timeline and recording of the mix),
`soak` (the robot plays about three minutes of a game with rendering, to look for runtime errors),
`debrief` (objectives and banners on screen, forced end of mission, the pages of the debrief),
`progress` (briefing with a test profile, each section of the workshop, accelerated end of mission, Progression page;
the score is artificially inflated there by a loss limit raised to 5,000, so the XP displayed is not representative),
`sensors` (predictor marker, laser lock, then each thermal filter and each cosmetic reticle, as screenshots),
`campaign` (briefing, campaign map with open and closed sectors, sector sheet, Nightmare difficulty, accelerated mission,
debrief with the announcement of a new sector),
`modes` (briefing with two mutators, mutators screen, page of the daily challenge and Endless Night, with a test profile),
`daily` (the daily challenge from end to end: briefing, game, debrief; launch with `--daily`, or `--daily=YYYY-MM-DD` to choose the date: without this option the session stays in campaign),
`endless` (Endless Night from end to end; `--endless --mission=mission_02`),
`places` (a framing of each named place of the chosen sector, with the minimap and the name displayed under the aim),
`urgent` (the priority of the moment: building to raze in red, URGENT banner, off-screen target, aim attracted for four seconds, next, street, special infected;
launch with `--difficulty=recruit` and `--text=0|1|2`; it prints the number of texts that overlap in each view then, over 259 frames of a loaded scene,
the number of frames where two texts overlap),
`lot8` (lot 8 in nine views: zone, red squares in white-hot and black-hot, the same shot without the help, guided shell in flight then after the impact, per-weapon reload,
metro group, street civilians; launch with `--difficulty=recruit` and `--text=0|1|2`; it prints the number of overlapping texts and the number of red squares in each view,
then, over 259 frames, the number of frames where two texts overlap),
`update` (the "Update" screen in each of its states — search, up to date, version available, download, verification, ready, failure, on Windows, Linux and macOS —, without network),
`quit` (the pause Q key, in two passes because the scene is reloaded: Q does nothing at the briefing or in game, the letter A of an AZERTY keyboard is not Q, the letter Q quits the game
and the briefing of the same sector comes back, with the same mode) and
`specials` (the colossus, the screamer and the alpha in close-up, then the supports; on some sectors the 150 to 300 m ring around the center
falls on no street and the shot of the infected is then skipped: try another sector). `--mission=mission_0X` and `--difficulty=…`
also apply to the autopilot, as do `--lang=fr|en|es|ru|de` (the scenario is played in that language) and `--noshots` (no screenshot: instead, each screen writes the size of its panel,
and reports "DÉBORDE" if it must be shrunk to fit in the 720 px of the window and "TROP RÉDUIT" if it must be shrunk by more than a quarter; this is what the GitHub build does in each language).

The ALSA error messages (no sound card) and "ObjectDB instances leaked" at the end of the run are harmless.

## Export and build (.exe, .deb, .dmg)

**The build happens at GitHub, not on a development machine**: the `.github/workflows/build.yml` workflow installs Godot
4.7.2 (SHA-512 checksums verified), exports the game and produces the three files.

| System | File | Built on | Installation |
|---|---|---|---|
| Windows 64-bit | `Stryge-<version>-windows-x86_64.exe` (a single file, `.pck` embedded) | Godot export on Linux | double-click; if SmartScreen shows up: "More info" then "Run anyway" |
| Ubuntu / Debian (amd64) | `stryge_<version>_amd64.deb` | `tools/release/build_deb.sh` | `sudo apt install ./stryge_<version>_amd64.deb`, then `stryge` or the applications menu |
| macOS (Apple Silicon and Intel) | `Stryge-<version>-macos-universal.dmg` | `hdiutil` on a macOS runner | drag Stryge into Applications; first launch: see `packaging/macos/LISEZMOI.txt` (copied into the image; in French) |

**The installed game reads these Releases.** The update (see "Updating the game") picks the file for each system by its extension (`.exe`, `.deb`, `.dmg`) and checks its SHA-256 checksum, read in the
GitHub API response or in `SHA256SUMS.txt`: do not change these names or these formats. It never offers a draft or a pre-release: so that a trial version (`v1.4.0-beta1`) is not offered to all
players, create the Release by hand on GitHub, ticking "Set as a pre-release" (the build attaches its files to it, see below); the number of a tag is not enough to make it a pre-release.
A game installed **before** this feature (`v1.2.0` and earlier versions) cannot update itself: a version that contains it has to be installed once by hand.

**Getting the files.** *Actions* tab of the repository > *Compilation (exe, deb, dmg)* (the workflow's name, in French, like the names of its jobs and steps) > *Run workflow*: the three files are in the
*Artifacts* of the run. For a GitHub *Release* (files + `SHA256SUMS.txt`), push a **tag made of `v` or `V` followed by any serial number**:

```bash
git tag v1.3.0 && git push origin v1.3.0      # or V2, v1.4.0-beta1, v2026-12-03...
```

Creating a *Release* from the GitHub website, with a new tag, comes to the same thing: a Release created this way by hand is kept (title and text),
and the files are attached to it at the end of the run.

**The serial number is the tag's.** The workflow writes it into `project.godot` (`config/version`) and into `export_presets.cfg` at the start of the build:
there is nothing to change in the repository to change version. (Up to `v1.2.0`, the tag had to be identical to `config/version`; `v1.1.0` then `v1.2.0` failed for that reason.)
The whole number names the files (`Stryge-1.4.0-beta1-windows-x86_64.exe`, `stryge_1.4.0-beta1_amd64.deb`, `Stryge-1.4.0-beta1-macos-universal.dmg`) and the Release;
Windows gets four numbers and macOS three, taken from the start of the number and completed with zeros (`1.4.0-beta1`: 1.4.0.0 and 1.4.0; `V2`: 2.0.0.0 and 2.0.0; 65535 at most per number).
Accepted: a `v` or a `V`, then a number that starts with a digit and ends with a digit or a letter, made of letters, digits, dots and hyphens
(`v1.3.0`, `V2`, `v1.4.0-beta1`, `v2026-12-03`). Everything else (no `v`, space, `_`, `+`, `~`...) is refused, with a message, by the "Version du jeu" step (game version): nothing is built.
*Run workflow* offers a "version" box (same rule, with the `v`) to build the files with another number **without a tag and without publishing a Release**; left empty, the
repository's version is used (today `1.2.0`, in `project.godot` and in `export_presets.cfg`: the workflow checks that it is the same in both places).

**If a run on a tag fails.** Look at the failing step first. If the code is not at fault (for example "The job was not acquired by Runner of type hosted":
GitHub found no free macOS machine for the `.dmg`, as for `v1.2.0` on December 3, 2026), open the run and click *Re-run failed jobs*: only the failed jobs start again,
with the files already built, and the Release is published at the end. If the code is at fault: fix it, merge into `main`, then **move the tag** onto the new commit
(re-running the failed run would replay the old commit); the Release already created is kept:

```bash
git fetch origin && git tag -f v1.3.0 origin/main && git push -f origin v1.3.0
```

**Measuring without building.** *Run workflow* also offers a "test_args" box: if it is not empty, only the test job runs (no export) and the runner
receives these options, for example `--lot10` (a single lot), `--bots=4` (the full suite) or `--botsonly --bots=16 --sector=mission_02 --level=veteran --seed0=9000`
(robot games for balancing); the log is in the "Essais du jeu" (game tests) job.

Before building anything, the workflow runs the translation check (`tools/i18n/check.py`) and the test suite, has each of the five languages play the screens and a complete game of the autopilot
(job "Écrans et partie complète en <language>", `update` and `quit` included) and fixes the serial number ("Version du jeu" step, see above),
then **runs the exported binary itself** (Linux, macOS, and the `.exe` on Windows) with the `-- --export-check` option (`scripts/dev/export_check.gd`), which checks
that the JSON data, the sounds (the five voice banks included) and the shaders are in the package.

**Why there are `*.wav.import` files in the repository.** The game reads its sounds directly (`AudioStreamWAV.load_from_file`) and its data
with `FileAccess`. A normal export imports the `.wav` files and no longer ships the original file: the game would be **silent without any error**.
Each `audio/**/*.wav.import` contains `importer="keep"` (file shipped as is). The `.json` files are shipped through the
`include_filter="*.json"` of the three presets of `export_presets.cfg`. A new `.wav` or `.json` read directly must follow the same rule.

**Manual export** (Godot 4.7.2 editor and its export templates installed):

```bash
godot --headless --path . --import
godot --headless --path . --export-release "Linux (x86_64)" build/linux/stryge.x86_64
tools/release/build_deb.sh build/linux/stryge.x86_64 1.2.0 build   # .deb package
```

**What these files are not.**

- They are **not signed** (no Authenticode, no Apple developer ID, no notarization): Windows and macOS show a
  warning at first launch. The `.app` gets an "ad hoc" signature (needed to start on Apple Silicon), which authenticates nobody.
- The `.exe` is a single file, without the ANGLE libraries: it assumes a native OpenGL 3.3 driver (a virtual machine or a very old
  graphics processor may fail to start). `application/export_angle` in `export_presets.cfg` is set to "Auto".
- The three packages were only checked **without a display** (start-up, data, sounds loaded). No human launched them on a real Windows, Mac or
  Ubuntu machine: the display, the sound as heard and the performance are not verified.
- No arm64 version (Linux, Windows), no 32-bit one; the `.dmg` is universal (Apple Silicon and Intel).
- The "Maintainer" field of the `.deb` is a generic address (`noreply@github.com`) to be replaced in `tools/release/build_deb.sh`.

## License

The code and the original content are under the **MIT license** (`LICENSE`, © 2026 Martial Limousin). This does **not** cover the maps
(`data/cities/*.json`, derived from IGN BD TOPO and OpenStreetMap), the synthetic voices or the Godot engine embedded in the executables:
their licenses, their mandatory attributions and what was not verified are in `THIRD_PARTY_NOTICES.md`.

## Known limits and next steps

- The maps are real for five sectors only, simplified (rectangles, flat roofs, flat ground) and, at the Stade de France and on
  the edges of La Défense, with deduced streets; the residents are game values (see "Real maps of Paris").
- **The sound has never been listened to.** It was made and checked in an environment with no sound card: levels,
  spectra, timeline of the lines, chaining of the bursts and the voices' intelligibility indicator were checked
  by signal analysis. The timbre of the weapons, the realism of the distortion and the balance of the voices remain to be judged by ear
  and tuned (see "Sound and radio").
- The grade thresholds and the rewards are tuned with a robot, not with players: they are probably too
  hard or too easy for a human. The economy of the progression (XP and credit gains, prices of the upgrades,
  grades) was set by calculation and checked by consistency tests, never played: it is probably too slow
  or too fast. Everything is tuned in the JSON files.
- The same goes for everything lot 5 adds: mutator bonuses, daily challenge bonuses, Endless Night gains, prices and
  effects of the supports, strength of the special infected. The test robot uses no support and no designator, although they are the intended
  answers to the specials: the measures are pessimistic, and nobody has played these modes.
- The daily challenge gives everyone the same **scenario** (sector, city, mutators, schedule of the waves), not an identical replay:
  the spawn positions and the targeted buildings depend on the orbit and on the state of the game. The ranking is local, unprotected,
  and the date is that of the machine's clock.
- The three special infected have no model of their own: it is the body of the other infected, at another scale (the colossus is
  enlarged ×1.7), and it is mostly the crosshair's diamond that tells them apart.
- The street data come from an OpenStreetMap extract that only covers Paris and La Défense; the metro stations are those of 2016 (lines 1 to 6 and 14).
- Replay of the best shot at the debrief is not done.
- The sound of the 25 mm burst loops at a fixed rate (1,800 rounds/min): the rate-of-fire upgrade speeds up the shots
  but not this sound.
- The alternative radio voices, the pitch and the saturation use Godot's bus effects: they have not been listened to.
- The radio gives directions and distances according to the point aimed at when the event happens.
- **The voices of the four new languages have never been listened to** (any more than the French ones). They were judged on measures: first-take success rate, speaking rate in seconds per phoneme,
  mean pitch (low or high voice), intelligibility indicator, level. The pronunciation (accent, foreign words such as "Nocturne", numbers), the timbre of each voice and the comprehension through the distortion
  are to be judged by ear. Good-quality voices are rare among free models: those that come out of `x-low` or `low` (Spanish, German) sound more metallic than the others.
- A single body model for all characters (variations in size, posture and gait), with no face
  or distinct clothes. They remain small on screen unless you zoom.
- The smoke is deliberately light: the explosions are tuned to stay readable in thermal view.
- Rectangular building footprints only.
- The civilians left inside a building are not individual characters, only a counter.
- **The Recruit's assisted aim has never been handled by a human**: its settings (speed, share that remains when the mouse moves, suspension duration)
  are starting values checked in simulation. It may get in the way or be too noticeable; everything is in the constants of `scripts/core/assist.gd`.
  The test robot does not use it.
- The order of the priorities (banner, arrow, magnet) is a heuristic, not a measure of what saves the most civilians.
- The text size only changes the game screen, the help and the pause: the menus keep their 12 to 15 px. With very large text, on a 720-line window, texts
  may touch each other (numbers in "Knowing what to do now"); the overlap checks only cover the test scenes.
- **Lot 8 has never been played by a human.** The 600 m zone, the red squares and the guided shots, the number and behavior of the street civilians (revised in lot 10), the metro groups,
  the 30% share of door seekers and the per-weapon reload are starting settings, checked by tests, simulation measures and screenshots.
  The test robot uses neither the squares nor the guided shells: the balancing figures do not measure their effect.
- **"Restrict the perimeter by 2" is an interpretation**: the dimension of the zone is divided by two (area ÷ 5). See "Reduced zone… (lot 8)" to switch to another reading.
- **The guided shot is a game abstraction**: a 25 mm or 40 mm shell cannot be guided. It only works for an infected surrounded by a red square, never on a building to raze,
  and it makes looking behind the buildings less useful (the masked street remains reachable). Setting `lock` to 0 in `data/difficulty.json` removes it, along with the squares.
- The street civilians never count as saved but do count as lost if they are devoured or hit (at the rate of `amb_lost_weight`, 30% of a loss, since lot 10): they can only cost points. `amb_target` at 0
  in the missions removes them; a higher value fills the streets more (the crowd is limited to 1,024 characters, of which 420 infected at most).
- The metro entrances are real stations for 8 / 4 / 2 / 2 / 0 of them (Les Halles, Latin Quarter, Montmartre, La Défense, Stade de France); the others are intersections.
  The scenery outside the 600 m disc is still drawn, but empty.
- A port to Rust (gdext) is possible later: the simulation is isolated from the display, which makes it easier.
- **Strategic sites (lot 9).** Twelve sites across the five sectors (see "Strategic sites… (lot 9)"), of which three are not police stations, hospitals or town halls in the strict sense: the Sûreté
  territoriale (in a very large 124 × 76 m building, probably the Poste du Louvre: we do not know which part), the former town hall of the 2nd arrondissement and the Champs-Élysées clinic (a small establishment of
  19 × 13 m, which the game treats as a clinic because OpenStreetMap names it that way). The town hall of the 5th is at the edge of the disc. The positions come from OpenStreetMap and from the national geocoder, snapped onto the buildings of the map (BD TOPO):
  a building may be only a part of the real one. The fallback hotspot (`boss.site`) is only used if all the sites of a sector have fallen.
  `tools/city/stations.json` replaces the original metro station repository, whose access was refused: its positions are those of the entrances already placed, slightly approximated (see `tools/city/README.md`).
- **The infection hotspot has never been played by a human**: lot 9 is covered by the test suite, which passes (see "What is verified, and what is not (lot 9)"). The hotspot is mandatory to win at all
  levels; its date, its sturdiness, its rate and its bonus are starting values. The radio lines of the hotspot have no recorded voice (text only), in any language.
- **Lot 10 has never been played by a human, nor looked at.** The durations of 5 to 6 minutes, the scattering of the spawns, the 90 to 135 street civilians who flee at 60 m and whom the infected follow,
  and their weight of 30% of a loss (`amb_lost_weight`, my setting) are starting values, checked by tests and by robot games, without screenshots: the rendering of the crowd (readability, feel of a lively street, display cost of 120 civilians and hundreds of infected) has not been seen. **Nightmare is harder for the robot than before** (6 to 16 wins out of 16 depending on the sector): I did not rebalance it. Since the games are 2 minutes shorter, the measures of November 26 ("Balancing") are those from before; the values in force are in `data/mission_0*.json`.
- **The pause Q key quits without confirmation.** That is what was asked for; on AZERTY the letter Q is also the aim-left key: a stray press after Esc loses the game in progress (nothing is saved).
  A confirmation would be easy to add in `quit_mission()` (`scripts/main.gd`).
- **The translations have not been proofread.** English, Spanish, Russian and German were written without a native speaker (see "Languages"); the automatic checks verify the form (formats, plurals, missing
  texts), not the correctness. The screens were looked at in German and in Russian on 1280 × 720 screenshots, not on a player's machine; at worst, the briefing shrinks to 81% to fit in the window.
  The text read by the radio is the translation of the displayed text (corrected by hand for numbers and a few words, see "Sound and radio"): an exchange may be a little longer or shorter than in French.
- **The update has not been played end to end.** See "Updating the game": the logic is covered without a network, the real search and download were tried once under Linux, but not the replacement of the `.exe`
  under Windows nor the installation under macOS. It does not verify a publisher signature (the files have none): a compromised repository would be enough to distribute a file together with its checksum.
