# Deenu's 3D story skill

**Type one line. Two agents argue until it is a story worth watching. You get every prompt to make it in 3D.**

A free skill for Claude. Tell it something like *"A girl on a sand board is chased by a giant desert beast"*. It asks three quick questions, then starts two agents: a **Storyteller** who writes and a **Director** who attacks every weak shot. When they agree, you get the shot plan, the story, and ready-to-paste prompts for the characters, the storyboard and the video. When your clips are ready, it joins them into one film.

<p>
<img src="media/fetch.webp" width="32%" alt="3D animation: a giant orange beast bursts out of the sand behind a girl on a sand board">
<img src="media/right-on-time.webp" width="32%" alt="3D animation: a whale rises from the sea with a pirate ship on its back">
<img src="media/the-other-eye.webp" width="32%" alt="3D animation: stone giants leap off a cliff after a boy">
</p>

*Made with Seedance 2.6 on Runway. The previews are small and silent; the real films have sound. The full prompts of the first one are in [`references/examples.md`](references/examples.md).*

## What you need
- **Claude Code**, in the Claude desktop app (Code tab) or the terminal
- **Runway**, for the pictures (Nano Banana 3) and the video (Seedance 2.6). You can paste the prompts there yourself. If your Runway is connected to Claude, Claude can do it for you, and it always tells you the price first.
- **ffmpeg**, only if you want Claude to join your clips. It is free, and Claude helps you install it.

The skill is free. The pictures and videos use your own Runway credits.

## Start
**1. Install it.** In the Claude desktop app, open the **Code** tab and paste this:
```
Install this skill for me: https://github.com/deenukhan/deenu-3d-story
```

**2. Give it one line.** Start a new session and paste:
```
Use Deenu's 3D story skill. A girl on a sand board is chased by a giant desert beast.
```

**3. Answer three questions:** how long, how many characters, and do they speak.

Then watch the two agents work. Everything they say to each other is saved in `talk.md`, so you can read the whole argument.

**4. Change anything**, the way you would tell a person:
```
Panel 2 feels too calm. Give me something with more action.
```

**5. Make it on Runway.** Character picture first, then the storyboard, then the video. The skill tells you what to paste where.

**6. A longer story?** Seedance 2.6 makes up to 30 seconds at a time, so the skill divides your story into scenes. When you have the clips, say:
```
Join my clips into one film.
```

## What the two agents sound like
From a real run with the line *"A boy's kite gets stolen by a cloud."* The Director said no twice.

> **Director, round 1:** "I would scroll at second 8.4, because the windmill is the tree again." *Verdict: again.*
>
> **Storyteller, round 2:** "Fixed: the windmill is gone. […] His decision is now the turning point."
>
> **Director, round 2:** "The most important moment is squeezed into two seconds with five actions." *Verdict: again.*
>
> **Director, round 3:** "I watched to the end, and I wanted to go back and look for the knot." *Verdict: pass.*

The first version was a chase with a sweet ending. The last one is about a boy who throws away his own kite to save the thief.

## More to try
```
Use Deenu's 3D story skill. A boy's kite gets stolen by a cloud.
```
```
Use Deenu's 3D story skill. A calm little girl is chased by pirates and keeps looking at her watch. 60 seconds.
```
```
Use Deenu's 3D story skill. A 15-second story ad for my own bakery.
```

## Good to know
- The two agents take a few minutes. That is the point: the first idea is rarely the best one.
- AI video is not perfect. The skill lists what usually goes wrong, and the words that fix it.
- Make your own characters. The skill won't copy existing characters, films or studios.
- Joining the clips happens on your computer. Nothing is uploaded.

## If you're Claude: how to install this skill
When someone asks you to install this skill from this link:

0. If you can't run commands on their computer, you are probably in the normal Claude chat. Tell them to open the Code tab in the Claude desktop app and paste the same line there.
1. Put it in their skills folder. The folder name must be exactly `deenu-3d-story`.
   - macOS/Linux: `git clone --depth 1 https://github.com/deenukhan/deenu-3d-story.git ~/.claude/skills/deenu-3d-story`
   - Windows (PowerShell): `git clone --depth 1 https://github.com/deenukhan/deenu-3d-story.git "$env:USERPROFILE\.claude\skills\deenu-3d-story"`
   - No git? Download https://github.com/deenukhan/deenu-3d-story/archive/refs/heads/main.zip, unzip it, and rename `deenu-3d-story-main` to `deenu-3d-story` in the same skills folder.
   - Already there? Update it with `git -C ~/.claude/skills/deenu-3d-story pull`
2. Check that `SKILL.md` is directly inside that folder.
3. Say it's installed, and that a new session will list it. If they want a story right now, read `SKILL.md` and follow it.

## What's inside
| | |
|---|---|
| `SKILL.md` | the steps Claude follows |
| `agents/` | the Storyteller and the Director |
| `references/` | what holds people, the three prompts, checks, a finished film with its full prompts |
| `scripts/film.py` | joins clips into one film, and turns a video into pictures so Claude can check it |

Made by [@neuraltech.ai](https://www.instagram.com/neuraltech.ai/). Seedance 2.6 is made by ByteDance and Nano Banana 3 by Google; both run on Runway.
