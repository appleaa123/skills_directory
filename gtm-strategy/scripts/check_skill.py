#!/usr/bin/env python3
"""Deterministic structural + hygiene checks for a business-playbook skill.

Invoked one check at a time by evals/<skill>.eval.md command criteria:

    python3 scripts/check_skill.py <check-name>

Run from the skill root (the eval runner does this automatically). Exits 0 on
pass, 1 on failure with a one-line reason on stderr. `all` runs every check.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_NAME = ROOT.name

# --- source-hygiene gate ------------------------------------------------------
# Terms that would tie this skill to any particular source (titles, people,
# brands, named clients, coined framework labels and catch-phrases) are stored
# only as truncated SHA-256 hashes of their normalised word sequence, so the
# gate itself does not republish the list. Every 1..MAX_TERM_WORDS-word window
# of the skill text is hashed and compared.
import hashlib

_BLOCKED_HASHES = frozenset(["00860a18cdad6a9e", "010962a29ad0345d", "0112d3578818a7d3", "0176736259c7ba6d", "02c27e8f99041769", "05531c8bf3c1dc67", "058e546060aebb6b", "05b1798e418313f1", "05bab0884f01b001", "066e5aadb0324091", "067c7a658cad5469", "06e58617fd3d6dc3", "07385f483935c5a0", "077824e65b500c63", "089343f9d21a970f", "08b784daf9263585", "08d90cf8604a48e6", "0922ae7dafa7a902", "0944544a56966b7b", "096eaa5b56be8253", "097ce83dd0f6a0dc", "09ba7e645c2c5b8e", "0a5cab4db0ed1cf3", "0aa99e39ee4a78d4", "0c527c682eab02b4", "0c57eb3f12d589f2", "0c61ef17fda52537", "0d04737cb390f319", "0dccf9df57429201", "0e055ff30479b126", "0e5c7abc21f27aea", "0eefabc744e596d9", "0fa5f3d3662d11d8", "0fea3a5beb188b89", "1098b7e28ebc5fcb", "111c06879bdf452e", "1213db3a32eaa5c6", "140ef91c97e95f88", "14200d43bbc41315", "14353c9fae841eb1", "14882014b35dee0c", "14946211e0bad9bf", "15025f32368e3ddc", "1564ccb4d397bba5", "15e676aa36e12833", "1611947dc44c48ee", "161c783b8f4e677f", "16740aaf317a3812", "17bfaec96c16e187", "17f2f99c91d24510", "193cb16da385358c", "1981cd7189eb53d6", "1a9c42d1d24de126", "1af324d1f7ff952e", "1b21acae3bc2ae54", "1b503d5b0daf6743", "1f1e2e4c41ee3739", "1fb378b040930fe4", "1fc6b1e1390763a1", "1fff0df2b21cd442", "2072c5c0b5f0930c", "2078df2e412362e5", "20eec3857cc4cdc3", "2337a5c76f2975c1", "23963449385962ea", "24710ef7e2d19bf6", "25997e1730e3d28a", "264d59df02a295f9", "26775b39c80f7192", "26b6ef0881c72402", "27a6a9f3ce4d4087", "28142e82447d3f55", "291a9d65990f20ad", "294eea4daa6b4446", "2a7a2b62372c7a18", "2c8379828950693d", "2e724b3174eb67e9", "2f1069bde7888d50", "2f89d9e6f71235af", "31b8444c8211f447", "332a70f40841118c", "33700578b48e7540", "3557b1fe75cd1d6f", "3614017d99ea1626", "371a71515e4a23bf", "37e2f2443db600c9", "394bfb3a03853e4d", "39d723fcdae76b1d", "3a3c7a7d6adfe378", "3aba5c8323b0ec30", "3b5fb9102e68deec", "3b62b9b5bdfc8129", "3b9efd9830f628b9", "3c0659694cffad06", "3df5f2d889656a57", "3e54f543f97eb9c9", "3ea78cf7db211cbc", "3ebbd2efec74adaa", "3efdbbb71b2ef33e", "3fe5143a51b63252", "41fa7f1079d885a8", "425eafed5829255a", "4311cdadab0c242a", "4355ccc2e18ad80a", "43849aa943bc78f4", "43f4e0404ddcacaa", "4465433d4514f3c6", "446f62cb4c121d2d", "4671cacaa49891b7", "4753a63da62987de", "49036a6dfc60128a", "49c53088554257ea", "4a4c34f2db489141", "4b6a80831d1a7708", "4c7999f6b26cf047", "4ce24f8ecb5a09a0", "4d9dbfe50d501f90", "4db06489f3a9aa70", "4eeb941cc7b8ec99", "4f1a21a1b947cbce", "5178af61febc11e5", "51a092d2eab4305f", "527b6dd99b64ee80", "52d93efde9f87225", "52ebe521b30288d2", "54aa4aa20e4208d5", "55c4c48bd04e33b9", "5661191156626a69", "56d0f511a2c0b556", "582737dcbb265d27", "58541b6145a1f610", "59ed1828cc96e096", "5be821212f488c78", "5bfedb39469b18e2", "5c1ea08908701926", "5c6bbb52b8805e02", "5d81e5ef06bbc8dc", "5dce7a2a4d552a86", "5e396740166d7969", "5e8bf108492dfd58", "5ebfbb91b50a9396", "5f36bb10fa66fdef", "5f3e3024675ba4b8", "5fa507e0df79700e", "61ea2a8760cc1647", "62469eb97965adcc", "6255f8625063fd30", "62f7409b65ed9e5b", "636ee37e8db4202e", "63d3e74f7aff92c5", "64573ce7819fa17c", "65062ed8056b9fd6", "655c4a3dae0d84c4", "662ec0b26adcc32e", "66cc53c94f509115", "6717cbe607f45c23", "6784cb435dbf4a2b", "6839df7ba19310d3", "6a51af76343bf602", "6ac05e8dbf56472e", "6be219f7baf83b0b", "6c40651d4680d8b1", "6c87cba94ff520e7", "6c9527b156dfa07e", "6d336e302634c09d", "6d66a0ff478b8ef3", "6d8712f5641f6076", "6dcbac4eaa4198c5", "6e39b9684f1c4ffc", "6ff42218bc53c90d", "6ff589c35b512b0e", "70634b4a1be54b21", "709d357bde23f902", "7279066abc30a46d", "73215eafa944bda0", "733b50ac33a80a9f", "7447c72ad274b3dd", "758c3c0dad33b7d2", "767cecd8004e585b", "76e4efc1c62c0932", "7748f4df605964a4", "7810e888fa262f92", "78669e2f88ab5613", "79a8f2cb56cddaab", "79d8a8037c3fbbf0", "7a0e0705761ae810", "7a45d19e45822db9", "7a4952e98010112e", "7ab251895cccba41", "7c783a80e5b95a82", "7f16c3d0a4f92afe", "7ff8e44441c0050a", "803cabdb5ead6592", "815f7250d5f85795", "81c2be8320cac1fc", "81cc6dea4659d7a9", "82040506c369853b", "827d329ee6fc9b21", "84eda5ef85265cc1", "8648cd40aa462cff", "867c417409822d9d", "86c6e4f9d7b43ea3", "86f73dfe7bb6a9e6", "8777dcc319f1ec32", "895c2711da3f4c52", "8af9f98af4803915", "8b160ad4c2eefc49", "8c33335c9f10e665", "8ced207adf8c7656", "8d1b7111efb46ef3", "8f2181eb56678ce1", "904a9a2d901e8755", "913a7b9d2f8743b1", "91571c891b406eda", "91aa0f8632b61d1e", "92355a1804dd9f41", "92791d79a7032894", "92cca92d66c35da3", "9321f84feb0a3062", "94629d315871eda1", "9533a3373a4483a3", "954f775230679543", "95c4e182cad825e9", "95f32b03409747bb", "96045bee6a2d2527", "96a8de8871bdd1ed", "96fdb583737ca8dc", "9716f21f049bbd74", "97cb01f095bba79e", "97f46be17305ac45", "98341fdfea92a136", "989b3376587f0f9f", "99817ac25b371dce", "9a77b5f0ee12ea50", "9c2bb61072be2ba1", "9d022ad89bb37ecb", "9d40a78a55bb6189", "9df032f693301a12", "9ea67dd334292928", "9ead7099b53d62ed", "9fee8d4bbba24a0f", "a033577583a75e7a", "a2214444b47fb25a", "a35a09f2777cfb89", "a401a590c5b82187", "a442f44dbf67b385", "a4c9cfb038be6776", "a4fc35d7266aebd6", "a6dfe908b3aed6db", "a70753cf323850ff", "a73e50d4794a1720", "a95acd43b92abdd2", "a9d3a5c1806554aa", "aad226149fbe8747", "ab353a1435fdadd6", "ad28b061ddeb9ab5", "ad595b799355a608", "ae1524bbec7945c1", "af9ee54946cdfc04", "afff27eba3d520a0", "b0394ba897f34e79", "b04c9032c616f495", "b1303f18e5b3ad73", "b1754b38b1f45edc", "b1fe9faa87ddffad", "b238118c19313088", "b2be620610c06f95", "b2e1661625dd04f4", "b3505351fdad1ed8", "b37ee385e0536967", "b39967d8af037a40", "b3cfdb7a54e305e0", "b49b58903071030f", "b4e02fc6b11ff397", "b50842f295d9a633", "b540d2cfe156ee40", "b6d70a81706a2e28", "b730dc3ff4fa2619", "b7d53ab7713a3c1f", "b91af48959165f70", "b9a513480ce8690b", "ba06cab3dc9506e3", "bab3a3e4b39dd1c3", "bb233ee0c6fd45b5", "bc864bc600cdff1e", "bd131d5bb989cf6f", "bd5659752c5533eb", "bd85e23b1d4a4375", "bd97efe498e464f4", "be23be2f00ecc306", "be8538fba112b319", "bec5ac264cbee304", "bf869e4f360983e9", "c07346bba2616f52", "c1ecce77898680be", "c20aa379d6b1cb7c", "c27c59eab3b96128", "c29e2519c629189a", "c4adc31c0bfc5a68", "c52e3da3dea2dd49", "c547beccf88c1877", "c59a6bc95625f2f9", "c6996ebcad8e053b", "c71445d7802d4c1c", "c85d5cd1bac3f7ae", "c8682342dea3c314", "c8b5580b9ce83447", "c92f363e32a2a238", "c930528b16bc84c4", "ca30586151404e6e", "ca4920e00543273f", "ca8c15608ef44735", "cc4fc89d77de630e", "cdc2d7646a70a0f1", "cdcd2976d6fb770b", "ce0dc94b5b7ec33d", "ce35b029b0e24a5e", "cee2fe947abf5d3c", "cefa8820a78940e0", "cf40298c13eae583", "d08e577f841de327", "d1d29c3c6820513a", "d239d52d0d2d047d", "d332bf7e600b029a", "d346a032a8c171f8", "d3a2db1e4f52781f", "d486132c54eb3c32", "d599459c8656aed1", "d6730f9196524e50", "d6b20ca972df474b", "d6e9accb1489eb2a", "d7511b01fc1e5f0f", "d8052aeaaf78ffdd", "d8b218b32fffea4d", "d8f91085560db9a7", "d951bc9e9ab8cc25", "da35497480325b76", "da96717e3d547934", "dafce9182b1c5bd3", "db1b7a814919100d", "dc218889f63cc558", "dc978ba36122a150", "dd84cf01534163f0", "ddb7a40b9751f459", "ddf06afeacd7766d", "de956466ab81d9f2", "dec40193bf1691d1", "dfea0b31db85d794", "e1d4ee97dcfa0f65", "e2cdeb207c8a9656", "e31557a4e85695ad", "e31d2f512c4b83cc", "e4184b44b514484e", "e49c01f012b03e7f", "e4a2ae8eecad84d4", "e548fb65edb40077", "e572e7e4c98582c9", "e6037ccf61b8923a", "e7b2b55d9a337253", "e7b3320af78db9e8", "e9f12c0d0a9959a2", "ea3c6123df4d3efd", "eaf57709789a2855", "eb7d71471793f15b", "ec46343211f73ce1", "ec6031806a0a0599", "ec65510254aae7ce", "ee1cf66bde3b2ff8", "eeecf85814215b61", "eeefeda986b9cac8", "efb23346f019bb34", "f067bf4b1e1b1403", "f0755333114447d1", "f0efbfe39a0b3ef9", "f1caa6212b0002d5", "f31a11fba8a65997", "f41b304473065798", "f49279fac2c347fb", "f5b6a90da2eca38b", "f5d2a7f19f55242e", "f753114f4ed3d6c8", "f77858e37c0c7e2a", "f97ffb0a537eb78b", "f9fbead28119da9f", "fac47a0aef2104a0", "fb165e362fe82f58", "fbf0e48d1fafa4b3", "fc95491d917f4d5b", "fcf57153b939f079", "fd046d5a118fc3b3", "fdec438ea518f588", "febd4f8f955c07d4", "ff42e06a7f26cc30", "ff43e74435f5cee9", "ff5f91bf040ffdf7"])
MAX_TERM_WORDS = 11
_WORD = re.compile(r"[a-z0-9'&]+")


class _HashedPhrases:
    """Minimal stand-in for a compiled regex: .search(text) -> match | None."""

    class _Match:
        def __init__(self, text: str) -> None:
            self._text = text

        def group(self, _i: int = 0) -> str:
            return self._text

    def search(self, text: str):
        words = _WORD.findall(text.lower().replace(".", " "))
        for i in range(len(words)):
            for n in range(1, MAX_TERM_WORDS + 1):
                if i + n > len(words):
                    break
                phrase = " ".join(words[i:i + n])
                if hashlib.sha256(phrase.encode()).hexdigest()[:16] in _BLOCKED_HASHES:
                    return self._Match(phrase)
        return None


SOURCE_IDENTIFIERS = _HashedPhrases()
COINED_LABELS = SOURCE_IDENTIFIERS  # one hashed list covers both classes

BOOK_STRUCTURE = re.compile(
    r"chapter\s+\d|section\s+(i{1,3}|iv|v)\b|volume\s+(i{1,3}|iv)\b|the author|epigraph"
    r"|\*\*(author|pages|generated)|sibling skill|trilogy"
    r"|the book (teaches|explains|says)|in the book",
    re.I,
)

REQUIRED_SKILL_SECTIONS = [
    "## When to use this",
    "## The core model",
    "## Problem",          # "## Problem → play index"
    "## Topic index",
    "## Supporting files",
    "## Scope",
]
REQUIRED_PLAY_SECTIONS = [
    "## When to use it",
    "## The method",
    "## Steps",
    "## Related plays",
]
# (file, min entries, entry pattern, min words) — guards against stubs without
# false-positiving on legitimately compact reference files.
SUPPORTING_FILES = [
    ("glossary.md", 15, r"^\*\*[^*]+\*\*", 300),
    ("patterns.md", 8, r"^#{2,3} ", 450),
    ("cheatsheet.md", 3, r"^## ", 350),
]


# Only the shipped skill content is scanned — not the eval harness or scripts.
_EXCLUDED_DIRS = {"evals", "scripts", ".git"}


def md_files() -> list[Path]:
    return sorted(
        p for p in ROOT.rglob("*.md")
        if not any(part in _EXCLUDED_DIRS for part in p.relative_to(ROOT).parts)
    )


def fail(msg: str) -> None:
    print(f"FAIL [{SKILL_NAME}]: {msg}", file=sys.stderr)
    sys.exit(1)


def ok(msg: str) -> None:
    print(f"ok [{SKILL_NAME}]: {msg}")
    sys.exit(0)


# --- checks -------------------------------------------------------------------

def check_frontmatter() -> None:
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not m:
        fail("SKILL.md has no YAML frontmatter")
    fm = m.group(1)
    top_keys = [
        ln.split(":", 1)[0].strip()
        for ln in fm.splitlines()
        if ln.strip() and not ln.startswith((" ", "\t"))
    ]
    extra = set(top_keys) - {"name", "description"}
    if extra:
        fail(f"unexpected frontmatter keys: {sorted(extra)}")
    if "name" not in top_keys or "description" not in top_keys:
        fail("frontmatter must define both name and description")
    if not re.search(rf"^name:\s*{re.escape(SKILL_NAME)}\s*$", fm, re.M):
        fail(f"frontmatter name does not match directory ({SKILL_NAME})")
    ok("frontmatter valid (name + description only, name matches dir)")


def check_description_clean() -> None:
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    fm = re.match(r"^---\n(.*?)\n---", text, re.S).group(1)
    d = re.search(r'description:\s*"?(.+?)"?\s*$', fm, re.S | re.M).group(1)
    for label, rx in (
        ("source identifier", SOURCE_IDENTIFIERS),
        ("coined label", COINED_LABELS),
        ("book-structure phrase", BOOK_STRUCTURE),
    ):
        hit = rx.search(d)
        if hit:
            fail(f"description contains a {label}: {hit.group(0)!r}")
    if "knowledge base" in d.lower():
        fail("description still framed as a 'knowledge base'")
    if "use when" not in d.lower():
        fail("description does not state trigger contexts ('Use when ...')")
    ok("description is a clean capability + trigger statement")


def check_skill_sections() -> None:
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    missing = [s for s in REQUIRED_SKILL_SECTIONS if s not in text]
    if missing:
        fail(f"SKILL.md missing sections: {missing}")
    ok("SKILL.md has all required sections")


def check_plays_present() -> None:
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    on_disk = {p.stem for p in (ROOT / "plays").glob("*.md")}
    # references may be explicit paths (plays/foo.md) or bare backticked slugs
    path_refs = set(re.findall(r"plays/([a-z0-9-]+)\.md", text))
    slug_refs = {s for s in re.findall(r"`([a-z][a-z0-9-]+-[a-z0-9-]+)`", text) if s in on_disk}
    referenced = path_refs | slug_refs
    if not referenced:
        fail("SKILL.md references no plays (neither plays/*.md links nor bare slugs)")
    missing = [p for p in sorted(path_refs) if p not in on_disk]
    if missing:
        fail(f"plays referenced by path in SKILL.md but missing: {missing}")
    orphans = sorted(on_disk - referenced)
    if orphans:
        fail(f"plays on disk never referenced from SKILL.md: {orphans}")
    ok(f"{len(referenced)} plays referenced and all present, no orphans")


def check_play_template() -> None:
    bad = []
    for p in sorted((ROOT / "plays").glob("*.md")):
        body = p.read_text(encoding="utf-8")
        missing = [s for s in REQUIRED_PLAY_SECTIONS if s not in body]
        if missing:
            bad.append(f"{p.name}: {missing}")
    if bad:
        fail("plays missing template sections -> " + "; ".join(bad))
    ok("every play follows the section template")


def check_supporting_files() -> None:
    for name, min_entries, pattern, min_words in SUPPORTING_FILES:
        f = ROOT / name
        if not f.exists():
            fail(f"{name} is missing")
        body = f.read_text(encoding="utf-8")
        entries = len(re.findall(pattern, body, re.M))
        words = len(body.split())
        if entries < min_entries:
            fail(f"{name} has only {entries} entries (want >= {min_entries}) — likely a stub")
        if words < min_words:
            fail(f"{name} is thin ({words} words < {min_words})")
    ok("glossary / patterns / cheatsheet all present, populated, above the stub floor")


def check_links_resolve() -> None:
    broken = []
    play_slugs = {p.stem for p in (ROOT / "plays").glob("*.md")}
    siblings = {"offer-design", "offer-monetization", "customer-acquisition"}
    for md in md_files():
        text = md.read_text(encoding="utf-8")
        # explicit path links
        for ref in re.findall(r"plays/([a-z0-9-]+)\.md", text):
            if ref not in play_slugs:
                broken.append(f"{md.name} -> plays/{ref}.md")
        # cross-skill path refs like `offer-design/plays/foo`
        for skill, ref in re.findall(
            r"(offer-design|offer-monetization|customer-acquisition)/plays/([a-z0-9-]+)", text
        ):
            if not (ROOT.parent / skill / "plays" / f"{ref}.md").exists():
                broken.append(f"{md.name} -> {skill}/plays/{ref}.md")
        # bare backticked slugs in a "Related plays" / index context
        for section in re.findall(
            r"(?:Related plays|Start with|play index)[\s\S]*?(?:\n#|\Z)", text
        ):
            for ref in re.findall(r"`([a-z][a-z0-9-]*-[a-z0-9-]+)`", section):
                head = ref.split("/")[0]
                if head in siblings:
                    slug = ref.split("/")[-1]
                    if not (ROOT.parent / head / "plays" / f"{slug}.md").exists():
                        broken.append(f"{md.name} -> {ref}")
                elif ref not in play_slugs:
                    broken.append(f"{md.name} -> `{ref}` (no such play)")
    # bundled deep-dive references like `deep-dives/offer/guarantees.md`
    for md in md_files():
        for ref in re.findall(r"(?:deep-dives/[a-z0-9-]+|templates)/[a-z0-9-]+\.md", md.read_text(encoding="utf-8")):
            if not (ROOT / ref).exists():
                broken.append(f"{md.relative_to(ROOT)} -> {ref}")
    if broken:
        fail("broken internal links -> " + "; ".join(sorted(set(broken))))
    ok("all play links (paths, cross-skill, bare slugs, deep-dives, templates) resolve")


def check_deep_dives_linked() -> None:
    """Every bundled deep-dive must be reachable from SKILL.md, a play, a
    workflow or a template — directly or through other deep-dives."""
    dives = {str(d.relative_to(ROOT)) for d in (ROOT / "deep-dives").glob("*/*.md")}
    if not dives:
        ok("no bundled deep-dives")
    link = re.compile(r"deep-dives/[a-z0-9-]+/[a-z0-9-]+\.md")
    seen = set()
    frontier = [p for p in md_files() if "deep-dives" not in p.parts]
    while frontier:
        text = frontier.pop().read_text(encoding="utf-8")
        for ref in link.findall(text):
            if ref in dives and ref not in seen:
                seen.add(ref)
                frontier.append(ROOT / ref)
    orphans = sorted(dives - seen)
    if orphans:
        fail(f"deep-dives not reachable from the skill: {orphans}")
    ok(f"{len(dives)} deep-dives bundled, all reachable from the skill")


def _scan(rx: re.Pattern, label: str) -> None:
    hits = []
    for md in md_files():
        for i, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            m = rx.search(line)
            if m:
                hits.append(f"{md.relative_to(ROOT)}:{i}: {m.group(0)!r}")
    if hits:
        fail(f"{label} found:\n  " + "\n  ".join(hits[:20]))
    ok(f"no {label} anywhere in the skill")


def check_no_source_identifiers() -> None:
    _scan(SOURCE_IDENTIFIERS, "source identifiers")


def check_no_coined_labels() -> None:
    _scan(COINED_LABELS, "coined labels")


def check_no_book_structure() -> None:
    _scan(BOOK_STRUCTURE, "book-structure markers")


CHECKS = {
    "frontmatter": check_frontmatter,
    "description-clean": check_description_clean,
    "skill-sections": check_skill_sections,
    "plays-present": check_plays_present,
    "play-template": check_play_template,
    "supporting-files": check_supporting_files,
    "links-resolve": check_links_resolve,
    "deep-dives-linked": check_deep_dives_linked,
    "no-source-identifiers": check_no_source_identifiers,
    "no-coined-labels": check_no_coined_labels,
    "no-book-structure": check_no_book_structure,
}


def main(argv: list[str]) -> int:
    if len(argv) != 1 or argv[0] not in {*CHECKS, "all"}:
        print(f"usage: check_skill.py [{'|'.join(CHECKS)}|all]", file=sys.stderr)
        return 2
    if argv[0] == "all":
        failures = 0
        for name, fn in CHECKS.items():
            try:
                fn()
            except SystemExit as e:
                if e.code:
                    failures += 1
        return 1 if failures else 0
    CHECKS[argv[0]]()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
