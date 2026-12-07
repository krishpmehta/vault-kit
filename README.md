# Vault Kit

**Give Claude a memory you own.** Vault Kit gives Claude a folder of notes about you. Claude reads them every time you start, so it remembers who you are and how you like answers.

You don't build anything yourself. You make one empty folder, send one sentence, answer five questions, and Claude builds the rest.

> **Before you start**
> - Do this on a laptop or desktop computer (Windows or Mac), not on a phone.
> - Plan about 20 minutes.
> - You need a Claude account with a paid plan: Pro or higher. Step 1 below shows how.

## What you get

An example after setup. Your names, areas and personality will differ.

```
My Vault/
├── CLAUDE.md      the front door: Claude reads it by itself
├── Me.md          the main file: who your assistant is, what it knows about you
├── Ideas/         one note per idea
├── Efforts/       one folder per area of your life, e.g. Garden/ Work/ Cooking/
├── Logs/          one note per day
├── Attachments/   images and files
└── System/        the map, the note formats and this kit
```

Your assistant learns only with your yes:

1. You work with it as usual.
2. At the end of a task, it suggests what to remember about you.
3. You say yes, and `Me.md` updates. You say no, and nothing is saved.
4. When you correct the same thing twice, it suggests a rule. Once a month it offers to tidy the rules.

## Three things to know

- **You choose the personality.** Name your assistant and pick its manner: a calm butler, a friendly coach, a blunt engineer, or plain and neutral. You can change it later with one sentence.
- **The writing style is fixed.** Every kit ships with the same style: answer first, short sentences, no filler, no flattery. The personality shows in word choice, never in length.

  | Without the kit | With the kit |
  | --- | --- |
  | Great question! There are several potential reasons why this might be happening, and it's worth noting that… | pip installed the package into a different Python. Run `python -m pip install requests` in the same terminal. |

- **You are in control.** Everything your assistant knows sits in plain text files in your folder. Nothing is hidden in an account, and nothing is saved without your yes.

## `Me.md` is yours

`Me.md` holds who your assistant is, what it knows about you and how it writes. Change or delete any line, however you like. You can do that in three ways, and all three change the same file:

| Open it with | What you see |
| --- | --- |
| Any text editor (Notepad on Windows, TextEdit on a Mac) | The plain text |
| Obsidian | The same text, with clickable links and tidy tables |
| Claude | Nothing to open: say "Add to my profile that I climb on Sundays" and it changes the file for you |

**Obsidian is a viewer, not a new system to learn.** Think of it as File Explorer or Finder for notes. It opens the same files. Nothing moves into it, and nothing breaks if you stop using it.

## Set it up

### 1. Get a Claude account and plan (once)

1. On your computer, go to [claude.ai](https://claude.ai) and choose **Sign up**. Use your email address; Claude sends you a code by email.
2. Choose the **Pro** plan. The price is shown there; you pay monthly by card.

Already have Pro or higher? Skip this step.

### 2. Install the Claude app (once)

1. Download the Claude desktop app from [claude.com/download](https://claude.com/download).
2. Open the downloaded file and install it, like any other program.
3. Open the app and sign in with the account from step 1.
4. Click **Code** in the sidebar. That is Claude Code: Claude working on the files in a folder on your computer. The normal chat cannot do this setup.

### 3. Make an empty folder

On Windows:

1. Open File Explorer and click **Documents**.
2. Right-click an empty spot, choose **New**, then **Folder**.
3. Type `My Vault` and press Enter.

On a Mac: open Finder, click **Documents**, choose **File → New Folder**, and name it `My Vault`.

Don't use Documents itself or the Desktop: Claude will add several folders, and they belong together in one place.

### 4. Open the folder in Claude

1. In the Code tab, look below the message box. If you see a choice of environment, choose **Local**.
2. Click the folder button beside it and choose **Open folder…**.
3. In the window that opens, click **Documents**, click **My Vault** once, then confirm.

### 5. Send one sentence

1. Click the copy button at the right end of the grey box below. It looks like two small overlapping squares.
2. Go back to the Claude app and click in the message box.
3. Press **Ctrl + V** (on a Mac: **Cmd + V**) to paste, then press **Enter**.

```
Download https://raw.githubusercontent.com/krishpmehta/vault-kit/main/Vault%20Kit.md into this folder as Vault Kit.md. Then read it and set up my system.
```

Claude now asks permission before each step: downloading the file, then writing each note. **You will see about 20 of these questions. That is normal. Click Allow each time.** To see fewer, switch the mode below the message box to **Accept edits** before you send the sentence.

Someone sent you `Vault Kit.md` directly? Put it in your folder and send: `Read Vault Kit.md and set up my system.`

### 6. Answer five questions

You may answer in any language. Claude then uses that language.

1. Your first name, what you do, and two to four areas of your life.
2. How comfortable you are with computers.
3. Your assistant's name, personality and language.
4. Whether the folder is backed up. "I don't know" is a fine answer.
5. One idea you had lately. It becomes your first note.

Claude then builds the folder, saves your idea, writes today's log and tells you what to try first. This takes a few minutes. Leave the app open.

## Every time after

Your assistant remembers you only in the Code tab, in your folder. The normal chat does not know you.

1. Open the Claude app.
2. Click **Code**.
3. Start a new session, and check that **My Vault** is the folder below the message box. If it isn't, use **Open folder…** as in step 4.
4. Write to your assistant as you would to a person. You don't need to introduce yourself.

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

Say them in your own language.

| Say | What happens |
| --- | --- |
| "Save this idea: …" | A note in `Ideas/`, with a next step |
| "Log that I …" | A line in today's log, your diary note for the day |
| "What did I do on Monday?" | It reads that one day |
| "Start a project for …" | A folder and a main note |
| "Add to my profile that …" | A change to `Me.md`, after your yes |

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
