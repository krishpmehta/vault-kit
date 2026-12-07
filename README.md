---
type: note
date: 2026-12-08
description: "README for the public Vault Kit repository: the idea, setup steps and first-week use."
---
# Vault Kit

**Give Claude a memory you own.** Vault Kit turns a folder on your computer into your assistant's memory: plain notes it reads at the start of every session. It knows who you are, how you like answers and what you are working on.

You don't build anything yourself. You put one file in a folder, answer five questions, and Claude builds the rest.

## What you get

An example after setup. Your names, areas and personality will differ.

```
My Vault/
├── CLAUDE.md      the front door: Claude Code reads it by itself
├── Me.md          the main file: who your assistant is, what it knows about you
├── Ideas/         one note per idea
├── Efforts/       one folder per area of your life, e.g. Uni/ Work/ Climbing/
├── Logs/          one note per day
├── Attachments/   images and files
└── System/        the map, the note formats and this kit
```

Your assistant learns only with your yes:

1. You work with it as usual.
2. At the end of a task, it suggests what to remember about you.
3. You say yes, and `Me.md` updates. You say no, and nothing is saved.
4. When the same correction comes up twice, it proposes a rule. Once a month it offers to tidy the rules.

## Three things to know

- **You choose the personality.** Name your assistant and pick its manner: a calm butler, a friendly coach, a blunt engineer, or plain and neutral. Change it later with one sentence.
- **The writing style is fixed.** Every kit ships with the same style: answer first, short sentences, no filler, no flattery. The personality shows in word choice, never in length.

  | Without the kit | With the kit |
  | --- | --- |
  | Great question! There are several potential reasons why this might be happening, and it's worth noting that… | pip installed the package into a different Python. Run `python -m pip install requests` in the same terminal. |

- **You are in control.** Everything your assistant knows sits in plain text files in your folder. Nothing is hidden in an account, and nothing is saved without your yes.

## `Me.md` is yours

`Me.md` holds who your assistant is, what it knows about you and how it writes. Change any line or delete any line, however you like. You can do that three ways, and all three edit the same file:

| Open it with | What you see |
| --- | --- |
| Any text editor (Notepad, TextEdit) | The plain text |
| Obsidian | The same text, with clickable links and tidy tables |
| Claude Code | Nothing to open: say "Add to my profile that I climb on Sundays" and it edits the file for you |

**Obsidian is a viewer, not a new system to learn.** Think of it as File Explorer or Finder for notes. It opens the same files. Nothing moves into it, and nothing breaks if you stop using it.

## Set it up (about fifteen minutes)

You need a computer (Windows or Mac) and a paid Claude plan: Pro or higher. Claude Code is included in it.

### 1. Install Claude Code (once)

1. Download the Claude desktop app from [claude.com/download](https://claude.com/download) and install it.
2. Open it and sign in with your Claude account.
3. Click **Code** at the top of the sidebar. That is Claude Code: Claude working on the files in a folder on your computer. The normal chat cannot do this setup.

### 2. Make a project folder

A project in Claude Code is simply one folder.

1. Create a new, empty folder, for example `My Vault` inside Documents. Not Documents itself, and not the Desktop.
2. In the Code tab, below the message box, set the environment to **Local**.
3. Click the folder button beside it, choose **Open folder…**, and pick your new folder.

### 3. Run the kit

Paste this into the message box and send it:

```
Download https://raw.githubusercontent.com/krishpmehta/vault-kit/main/Vault%20Kit.md into this folder as Vault Kit.md. Then read it and set up my system.
```

Claude asks permission before it downloads the file and before it writes files. Click **Allow** each time. Too many questions? Switch the mode below the message box to **Accept edits** for the setup.

Someone sent you `Vault Kit.md` directly? Put it in your folder and send: `Read Vault Kit.md and set up my system.`

### 4. Answer five questions

1. Your first name, what you do, and two to four areas of your life.
2. How comfortable you are with tech.
3. Your assistant's name, personality and language.
4. Whether the folder is backed up.
5. One idea you had lately. It becomes your first note.

Claude then builds the folder, saves your idea, writes today's log and tells you what to try first.

### 5. Use it

- Start a **new session** in the same folder for each new task. Your assistant reads `Me.md` by itself.
- Week two, optional: install Obsidian from [obsidian.md](https://obsidian.md), choose **Open folder as vault**, and pick the same folder.

## How Claude reads `Me.md` without being asked

Claude Code always loads a file called `CLAUDE.md` from the folder you open. The kit puts three lines in it that point to `Me.md`. So every session starts the same way:

```
New session  →  CLAUDE.md  →  Me.md  →  Vault Map (only when a task needs your notes)
```

It reads as little as possible: every file it opens uses part of your plan's limit.

Want your assistant in other folders too? Send this once:

```
Make my assistant start from my Me.md in every folder, not just this one.
```

Claude adds one line to your personal `CLAUDE.md`: `C:\Users\<you>\.claude\CLAUDE.md` on Windows, `~/.claude/CLAUDE.md` on a Mac.

## Five things to say in your first week

| Say | What happens |
| --- | --- |
| "Save this idea: …" | A note in `Ideas/`, with a next step |
| "Log that I …" | A line in today's log |
| "What did I do on Monday?" | It reads that one day |
| "Start a project for …" | A folder and a main note |
| "Add to my profile that …" | An edit to `Me.md`, after your yes |

## Safe by default

- **Nothing deleted without asking.** Your assistant adds freely, but asks before it overwrites or deletes anything. Setup also checks that your folder is backed up.
- **Keep secrets out.** What Claude reads is sent to Anthropic to work on it. Passwords, card numbers and similar details don't belong in these notes.
- **Something broken?** Say: `Something's wrong with my vault. Read System/Vault Kit.md and repair it.` Claude checks every file and fixes what it safely can.
- **Newer kit?** Put the new `Vault Kit.md` in your vault folder and say `Upgrade my vault with the new kit.` It only adds, and shows you each change first.

## Feedback

Setup writes `System/kit-feedback.md` with anything that was unclear. Send it to whoever gave you this kit, or open an issue here.

## Files in this repo

| File | What it is |
| --- | --- |
| `Vault Kit.md` | The kit. Claude follows it to set up, upgrade or repair a vault. |
| `README.md` | This guide. |
| `LICENSE` | MIT: use, change and share it freely; keep the copyright line. |
