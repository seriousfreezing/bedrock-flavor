## Scripts

* `runall.py` - Runs mapping and porting for both profiles, with an optional shared input download.
* `downloader.py` - Downloads the latest stable Java Edition language files, all stable Bedrock `.lang` files, and Estonian from the latest language-pack release.
* `mapper.py` - Creates profile-specific CSV key mappings by comparing English Java and Bedrock strings.
* `porter.py` - Uses the selected profile's source data to create Java Edition `.json` files.

## Files

* `Input/` - Downloaded Java `.json` and Bedrock `.lang` language files.
* `Extra-BedrockFlavor/` - BedrockFlavor mapping CSVs and configuration, including `source-en_us.json`, `overrides.json`, `prefixes.json`, and locale-specific `extra-*.json` files.
* `Extra-Bedrocking/` - Bedrocking source strings, profile-scoped CSV mappings, and locale-specific `extra-*.json` files.
* Each profile's `mappings.csv` is generated automatically; `extra-mappings.csv` contains additional human-created mappings.
* `Output-BedrockFlavor/` and `Output-Bedrocking/` - Generated Java Edition `.json` language files for each profile.
* `requirements.txt` - Required Python libraries for running all scripts used in the project.

## How to use

1. [Download Python](https://www.python.org/downloads/)
2. Install the requirements with PIP: `python -m pip install -r requirements.txt`
3. Run `python runall.py` to download shared inputs and build both profiles.
   * Add `false` to skip downloading and use local files in `Input/`, e.g. `python runall.py false`. The default is `true`.
   * Add `--pack <profile>` to build only one profile, e.g. `--pack bedrockflavor`, `--pack bedrocking` or the name of a mod. For example, `python runall.py false --pack bedrocking` builds Bedrocking from local inputs. `--pack mods` builds all mods. A profile that does not exist is rejected with the list of the ones found.
4. Find generated language files in the matching `Output-*` directory.

Both profiles use the shared Bedrock `.lang` and Java `.json` files in `Input/`. BedrockFlavor ports generic Bedrock mappings and supplements them with its source strings and locale extras. Bedrocking generates and consumes mappings only for keys in its source strings, then applies its locale extras; generic vanilla mappings are filtered out.
- `source-en_us.json` supplies profile-specific English strings and allowed mapping targets; for Bedrocking these are the base output entries for `en_us`.
- `extra-*.json` adds or replaces strings for a specific Java language after generic mapping.
- `overrides.json` replaces output values.
- `prefixes.json` adds prefixes to mapped output values.
Language files are paired automatically when their locale codes match, ignoring case; Bedrock languages without a matching Java language file are skipped.

## Profiles (automatic) and mod translations

Profiles are found automatically, so the scripts never need to be edited to add one:

* Every `Extra-<Name>/` folder that contains a `source-en_us.json` is a profile and writes to `Output-<Name>/`. Use it with `--pack <name>` (not case-sensitive).
* Every `Extra-Mods/<modid>/` folder that contains a `source-en_us.json` is a mod profile and writes to `Output-Mods/assets/<modid>/lang/<lang>.json`, ready to be copied into the root of the resource pack. Use it with `--pack <modid>`, or `--pack mods` for all of them.
* Folders starting with `_` or `.` (like `Extra-Mods/_example/`) are ignored.

Inside each profile folder the usual files apply: `source-en_us.json` (required), and optionally `extra-<lang>.json`, `extra-mappings.csv`, `exclude.txt`, `prefixes.json`, `suffixes.json` and `overrides.json`. `mappings.csv` is generated. Only BedrockFlavor also maps the generic Java Edition strings; every other profile (Bedrocking, mods...) only uses the strings of its own `source-en_us.json`, matched by their English text against the Bedrock `en_US.lang`, so the text must be identical to the Bedrock one (punctuation included). Languages without any string are not written.

**Mods that only read translations from their own namespace** (`assets/<modid>/lang/`): open the mod `.jar`, take the folder name inside `assets/` and create `Extra-Mods/<modid>/` with that exact name (lowercase letters, digits, `_`, `-`, `.`), e.g. `Extra-Mods/lysten/source-en_us.json`. Copy `Extra-Mods/_example/` to start. Do not repeat the mod's keys in the BedrockFlavor `source-en_us.json`.

## Credit

Code and Estonian translations forked from https://github.com/Madis0/mc-language-porter :)