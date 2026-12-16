# Monocraft Font

A resource pack for Minecraft 26.4 that draws all of the game's text — menus, chat, signs, item
names — in [Monocraft](https://github.com/IdreesInc/Monocraft), a monospaced font made in the
style of the Minecraft UI typeface. It sits on exactly the same pixel grid as the vanilla font,
so text stays sharp at every GUI scale.

*[Po polsku niżej.](#user-content-po-polsku)*

<p><img src="icon.png" width="160" alt="Monocraft Font icon"></p>

![Vanilla title screen next to the same screen with Monocraft Font](screenshots/title-comparison.png)

Tested on a MacBook Air M1 with Minecraft 26.3, October 2026, at GUI scale 3, in English and
Polish; the screenshots above are taken in the game, pixel for pixel.

## Install

1. Get the pack from [Modrinth](https://modrinth.com/resourcepack/monocraft-font): in the Modrinth
   App search for **Monocraft Font** and click **Install**, or download
   the `.zip` from Modrinth or from
   [Releases](https://github.com/EnderNoch/Monocraft-Font/releases/latest) and put it, still
   zipped, in the profile's `resourcepacks` folder.
2. In the game: **Options → Resource Packs**, move **Monocraft Font** to the right-hand list and
   click **Done**.

## Good to know

- **Every pixel lands on a whole screen pixel.** Monocraft centres a few narrow letters (f, i, k,
  l, t and their accented forms) half a pixel off the grid, which Minecraft would draw as uneven
  stems; this pack moves those 30 glyphs half a pixel to the right.
- **"..." becomes "…" in every language.** Monocraft gives each dot a full letter's width, so
  three dots come out wide and gappy; the pack swaps them for the single "…" character in the
  game's own text (Polish already uses it). Text from mods is not changed.
- **Long labels come out a little wider.** Monocraft is monospaced, so every letter takes the same
  width; a few long button labels scroll, the same way they do in vanilla when they don't fit.
- **Most languages are covered.** Latin with accents (Polish, German, French and more), Cyrillic,
  Greek and more; anything Monocraft lacks is drawn by the vanilla font.
- **The rest stays vanilla.** The Force Unicode Font option and the enchanting table and Illager
  fonts are not touched.
- **Other packs that change the font** win only if they sit above Monocraft Font in the list; put
  it at the top to be sure.

## Building

```
./publish.sh build
```

The zip ends up in `dist/`. After a Minecraft update, run `tools/make_lang.py` first: it rewrites
the "…" strings in `pack/assets/minecraft/lang/` from the game's own language files.
`./publish.sh` without `build` also uploads it to Modrinth as the version in `VERSION` (set
`CHANGELOG="what changed"` first); the token is read from `MODRINTH_TOKEN`, or else from
`~/.config/modrinth/token`.

## Credits and license

Monocraft is made by Idrees Hassan and licensed under the SIL Open Font License 1.1 — its license
is in [pack/LICENSE-Monocraft.txt](pack/LICENSE-Monocraft.txt). The copy in this pack is modified:
30 glyphs are moved half a pixel to the right onto the pixel grid and the TrueType hinting tables
are removed; nothing else is changed, and the modified font stays under the same license. This
pack is not affiliated with the Monocraft project.

The rest of this repository is MIT licensed, see [LICENSE](LICENSE).

Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.

---

## Po polsku

*[In English above.](#user-content-monocraft-font)*

Paczka zasobów do Minecrafta 26.4, która rysuje cały tekst w grze (menu, czat, tabliczki, nazwy
przedmiotów) czcionką [Monocraft](https://github.com/IdreesInc/Monocraft), czyli czcionką o stałej
szerokości znaków zrobioną w stylu czcionki interfejsu Minecrafta. Leży dokładnie na tej samej
siatce pikseli co zwykła czcionka gry, więc tekst jest ostry przy każdej skali interfejsu.

<p><img src="icon.png" width="160" alt="Ikona Monocraft Font"></p>

![Ekran główny vanilli obok tego samego ekranu z Monocraft Font](screenshots/title-comparison.png)

Sprawdzona na MacBooku Air M1 z Minecraftem 26.3, październik 2026, przy skali interfejsu 3, po
angielsku i po polsku; zrzuty wyżej są zrobione w grze, co do piksela.

### Instalacja

1. Pobierz paczkę z [Modrinth](https://modrinth.com/resourcepack/monocraft-font): w Modrinth App
   wyszukaj **Monocraft Font** i kliknij **Install** albo pobierz plik `.zip` z Modrinth lub z
   [Releases](https://github.com/EnderNoch/Monocraft-Font/releases/latest) i wrzuć go, bez
   rozpakowywania, do folderu `resourcepacks` profilu.
2. W grze: **Opcje → Paczki zasobów**, przenieś **Monocraft Font** na prawą listę i kliknij
   **Gotowe**.

### Dobrze wiedzieć

- **Każdy piksel trafia w pełny piksel ekranu.** Monocraft wyśrodkowuje kilka wąskich liter (f, i,
  k, l, t i ich wersje z akcentami) o pół piksela poza siatką, co Minecraft narysowałby jako
  nierówne kreski; ta paczka przesuwa te 30 znaków o pół piksela w prawo.
- **„...” zmienia się w „…” w każdym języku.** Monocraft daje każdej kropce pełną szerokość litery,
  więc trzy kropki wychodzą szerokie i rozstrzelone; paczka zamienia je na jeden znak „…” w
  tekstach samej gry (polski już go używa). Tekstów z modów nie zmienia.
- **Długie napisy wychodzą trochę szersze.** Monocraft ma stałą szerokość znaków, więc każda
  litera zajmuje tyle samo miejsca; kilka długich napisów na przyciskach się przewija, tak samo jak
  w vanilli, gdy się nie mieszczą.
- **Większość języków jest obsłużona.** Alfabet łaciński z akcentami (polski, niemiecki, francuski
  i inne), cyrylica, greka i więcej; czego Monocraft nie ma, rysuje zwykła czcionka gry.
- **Reszta zostaje jak w vanilli.** Opcja Wymuś czcionkę Unicode oraz czcionki stołu do zaklinania
  i illagerów są nietknięte.
- **Inne paczki, które zmieniają czcionkę**, wygrywają tylko wtedy, gdy są nad Monocraft Font na
  liście; dla pewności ustaw ją na samej górze.

### Budowanie

```
./publish.sh build
```

Plik zip ląduje w `dist/`. Po aktualizacji Minecrafta najpierw uruchom `tools/make_lang.py`:
odtwarza napisy z „…” w `pack/assets/minecraft/lang/` z plików językowych samej gry.
`./publish.sh` bez `build` wysyła go też na Modrinth jako wersję z pliku `VERSION` (najpierw ustaw
`CHANGELOG="co się zmieniło"`); token jest czytany z `MODRINTH_TOKEN`, a jeśli go nie ma, z
`~/.config/modrinth/token`.

### Autorzy i licencja

Monocraft stworzył Idrees Hassan na licencji SIL Open Font License 1.1; jej treść jest w
[pack/LICENSE-Monocraft.txt](pack/LICENSE-Monocraft.txt). Kopia w tej paczce jest zmieniona: 30
znaków jest przesuniętych o pół piksela w prawo na siatkę pikseli, a tabele hintingu TrueType są
usunięte; nic poza tym się nie zmieniło, a zmieniona czcionka zostaje na tej samej licencji. Ta
paczka nie jest powiązana z projektem Monocraft.

Reszta tego repozytorium jest na licencji MIT, zobacz [LICENSE](LICENSE).

To nie jest oficjalny produkt Minecraft. Nie jest zatwierdzony przez Mojang ani Microsoft ani z
nimi powiązany.
