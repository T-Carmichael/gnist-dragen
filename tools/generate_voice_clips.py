"""
Genererer én dansk lydfil (MP3) pr. ord/udtryk appen kan sige, med Microsoft
Edge's gratis tekst-til-tale-tjeneste ("edge-tts") - samme stemme som bruges i
intro-videoen. Erstatter telefonens indbyggede tale (speechSynthesis), som ofte
ikke virker inde i appens WebView.

FORUDSÆTNINGER - kør dette i terminalen først (samme som ved intro-videoen):
    pip install edge-tts

KØR SCRIPTET (fra roden af gnist-dragen-reposet):
    python tools/generate_voice_clips.py

OUTPUT:
    www/assets/voice/<slug>.mp3 - én fil pr. ord

Kør derefter:
    npx cap sync android
    npx cap sync ios
og byg appen igen i Android Studio / Xcode.
"""

import asyncio
import re
import unicodedata
from pathlib import Path

import edge_tts

HERE = Path(__file__).parent
OUT_DIR = HERE.parent / "www" / "assets" / "voice"

VOICE = "da-DK-ChristelNeural"

# Alle ord/udtryk appen kan sige (udtrukket fra www/app.html)
WORDS = [
    'Aften', 'Bagved', 'Bange', 'Blå', 'Dag', 'Efter', 'Eftermiddag', 'En',
    'Fem', 'Fire', 'Firkant', 'Foran', 'Formiddag', 'Forskrækket', 'Forstå',
    'Frisk', 'Få', 'Føle', 'Før', 'Genkende', 'Glad', 'Glemme', 'Grøn',
    'Gul', 'Hjerte', 'Huske', 'I', 'Inde', 'Ked af det', 'Kort', 'Lang',
    'Lilla', 'Lille', 'Lytte', 'Mange', 'Morgen', 'Nat', 'Nede', 'Ni',
    'Oppe', 'Orange', 'Otte', 'Over', 'Overrasket', 'Pink', 'Pletter',
    'Prikker', 'På', 'Rund', 'Rød', 'Seks', 'Snakke', 'Spørge', 'Stjerne',
    'Stor', 'Striber', 'Sur', 'Svare', 'Syv', 'Tern', 'Ti', 'To', 'Tre',
    'Trekant', 'Træt', 'Turkis', 'Tyk', 'Tynd', 'Ude', 'Under', 'Ønske',
]


def slugify(word: str) -> str:
    """Skal give PRÆCIS samme resultat som slugify() i www/app.html."""
    text = word.lower()
    text = (text
            .replace('æ', 'ae').replace('ø', 'oe').replace('å', 'aa'))
    text = unicodedata.normalize('NFKD', text)
    text = text.encode('ascii', 'ignore').decode('ascii')
    text = re.sub(r'[^a-z0-9]+', '_', text).strip('_')
    return text


async def make_clip(word, path):
    communicate = edge_tts.Communicate(word, VOICE)
    await communicate.save(str(path))


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Genererer {len(WORDS)} lydfiler til {OUT_DIR} ...")
    for i, word in enumerate(WORDS, 1):
        slug = slugify(word)
        path = OUT_DIR / f"{slug}.mp3"
        if path.exists():
            print(f"  [{i}/{len(WORDS)}] {word!r} -> {path.name} (findes allerede, springer over)")
            continue
        print(f"  [{i}/{len(WORDS)}] {word!r} -> {path.name}")
        asyncio.run(make_clip(word, path))
    print("Færdig!")


if __name__ == "__main__":
    main()
