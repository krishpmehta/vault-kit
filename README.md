---
type: note
date: 2026-12-07
description: "README for the public Vault Kit repository."
---
# Vault Kit

A starter kit that turns a folder into a personal assistant's memory: plain markdown notes that Claude Code reads at the start of every session.

**Start here:** https://krishpmehta.github.io/vault-kit/

The page explains the idea and walks you through setup. Its **Copy setup message** button copies the whole kit, ready to paste into Claude Code.

## What's in this repo

| File | What it is |
| --- | --- |
| `Vault Kit.md` | The kit. Claude follows it to set up, upgrade or repair a vault. |
| `index.html` | The guide page, built from `site/`. |
| `site/page.src.html` | The page source. |
| `site/build.py` | Embeds the kit into the page: `python site/build.py` |

## Use without the page

1. Put `Vault Kit.md` in an empty folder.
2. Open that folder in Claude Code.
3. Say: "Read Vault Kit.md and set up my system."

To upgrade later, put the newer `Vault Kit.md` in the vault folder and say "Upgrade my vault with the new kit."
