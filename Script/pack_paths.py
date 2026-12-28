from collections import namedtuple
from pathlib import Path


DEFAULT_PACK = "bedrockflavor"
# The only profile that also maps the generic Java Edition strings.
# Every other profile only uses the strings of its own source-en_us.json.
GENERIC_PACK = "bedrockflavor"

EXTRA_PREFIX = "Extra-"
MODS_EXTRA_FOLDER = "Extra-Mods"      # one sub-folder per mod: Extra-Mods/<modid>/
MODS_OUTPUT_FOLDER = "Output-Mods"    # output mirrors the pack: Output-Mods/<modid>/lang/

PackInfo = namedtuple("PackInfo", "extra output is_mod")


def discover_packs(script_dir):
    """Find every profile automatically.

    * Every Extra-<Name>/ folder with a source-en_us.json is a profile (output: Output-<Name>/).
    * Every Extra-Mods/<ModName>/ folder with a source-en_us.json is a mod profile
      (output: Output-Mods/<modname>/lang/).
    Folders starting with "_" or "." are ignored.

    Returns ({lowercase name: PackInfo}, [warnings]).
    """
    script_dir = Path(script_dir)
    packs = {}
    warnings = []

    for folder in sorted(script_dir.iterdir()):
        if (
            folder.is_dir()
            and folder.name.startswith(EXTRA_PREFIX)
            and folder.name != MODS_EXTRA_FOLDER
            and len(folder.name) > len(EXTRA_PREFIX)
            and (folder / "source-en_us.json").exists()
        ):
            name = folder.name[len(EXTRA_PREFIX):]
            packs[name.casefold()] = PackInfo(folder.name, f"Output-{name}", False)

    mods_directory = script_dir / MODS_EXTRA_FOLDER
    if mods_directory.is_dir():
        for folder in sorted(mods_directory.iterdir()):
            if (
                not folder.is_dir()
                or folder.name.startswith(("_", "."))
                or not (folder / "source-en_us.json").exists()
            ):
                continue
            key = folder.name.casefold()
            if key in packs:
                warnings.append(
                    f"Mod folder '{folder.name}' ignored: a profile with this name already exists."
                )
                continue
            packs[key] = PackInfo(
                f"{MODS_EXTRA_FOLDER}/{folder.name}",
                f"{MODS_OUTPUT_FOLDER}/{folder.name.lower()}/lang",
                True,
            )

    return packs, warnings


PACKS, PACK_WARNINGS = discover_packs(Path(__file__).resolve().parent)


def add_pack_argument(parser, default=DEFAULT_PACK):
    if default not in PACKS and PACKS:
        default = next(iter(PACKS))
    parser.add_argument(
        "--pack",
        type=str.lower,
        choices=tuple(PACKS),
        default=default,
        help="Select the profile: any Extra-<Name> folder, or a mod folder inside Extra-Mods/.",
    )


def get_pack_paths(script_dir, pack=DEFAULT_PACK):
    pack_name = pack.casefold()
    if pack_name not in PACKS:
        choices = ", ".join(PACKS) or "(no Extra-<Name> folder with a source-en_us.json found)"
        raise ValueError(f"Unknown pack '{pack}'. Choose from: {choices}.")

    info = PACKS[pack_name]
    return Path(script_dir) / info.extra, Path(script_dir) / info.output