# Sonic Genesis Trilogy - The Complete Classics

A planned Mega Drive/Genesis ROM-hack project for Sonic 1, Sonic 2, and Sonic 3 & Knuckles. The goal is three separately versioned patch releases with a shared story spanning all 32 requested zones, seven playable-character configurations, and the requested menus, stages, objects, bosses, audio, graphics, and cutscenes.

## Current status

This repository currently provides ROM-input verification and project scope documentation; it does not yet contain a playable hack or patch files. The full feature set needs game-specific technical research and implementation for each ROM.

## Local ROM inputs

The verifier expects these exact revisions in a local `roms/` directory:

| File | Supported revision | SHA-256 |
| --- | --- | --- |
| `sonic1.bin` | Sonic the Hedgehog (USA, Europe) | `46160baa06362c711c9f1a5017cb7371026444936c8af5e93a78996cf32ff2a6` |
| `sonic2.bin` | Sonic the Hedgehog 2 (World) (Rev A) | `193bc4064ce0daf27ea9e908ed246d87ec576cc294833badebb590b6ad8e8f6b` |
| `sonic3k.bin` | Sonic the Hedgehog 3 & Knuckles (World) | `fba0677fde9f76df93f3e98d6310d8af68b9847bde16e253d73cd4dd8134ed23` |

Place your own legally obtained ROM copies in `roms/`; this directory is ignored by Git. Check the local inputs before working:

```sh
python3 tools/verify_roms.py
```

The accepted fingerprints identify the revisions previously supplied to this project. A different revision is rejected until it is explicitly researched and supported. The verifier checks inputs only; it does not modify or create ROMs.

## Patch-only release requirements

- Release patch files and original hack-created code/assets only, never complete ROM images or extracted commercial game data.
- Keep local ROM inputs and generated ROM builds out of version control and release packages.
- Document which exact base revision each patch supports and provide instructions for applying it locally.
- Test each result in Genesis Plus GX using the exact supported base ROM revision.
- Verify licenses/permission for every contributed asset, including the existing Amy sprite, before including it in a release.

The requested design includes Sonic & Tails, Sonic, Tails, Knuckles, Knuckles & Tails, Amy, and Amy & Tails; the complete zone sequence from Green Hill through Doomsday; and new title/menu/options, character and level selection, special/bonus stages, enemies, objects, bosses, music, SFX, palettes, scripts, graphics, gimmicks, and cutscenes. SonLVL and Flex 2 are candidate tools; compatibility with all three target games must be confirmed before depending on them.

The proposed story order, target-game grouping, character configurations, and feature checklist are recorded in [`data/story_mode.json`](data/story_mode.json). This is a scope manifest, not an implementation of those game features.
