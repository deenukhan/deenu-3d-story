---
name: deenu-3d-story
description: Deenu's 3D story skill. Turns a one-line idea into a complete 3D animated story for Seedance 2.6 on Runway. Asks three quick questions, then starts two agents, a Storyteller and a Director, who argue with each other until the story holds people every two or three seconds. Gives the shot plan, the story, and ready-to-paste character, storyboard and video prompts, changes them on feedback, splits stories over 30 seconds into scenes, and joins the finished clips into one film. Use whenever someone says "3D story skill" or "Deenu's 3D story skill", or asks for a 3D animated story, 3D cartoon, kids' story video, animated series, chase or adventure film, story-style ad, storyboard or Seedance 2.6 story prompt. Also use to join finished story clips into one video.
---

# Deenu's 3D story skill

The person gives you one line. You give them a 3D animated story worth watching to the end, and every prompt they need to make it. They never have to write a prompt.

**The look:** a high-end 3D animated family film. Big expressive eyes, soft rounded shapes, rich fur, cloth and stone, bright daylight, strong colours, deep backgrounds.

## Rules that never bend
1. **Everything is original.** No existing characters, films, series, studios or artists, not even as "in the style of". No lookalikes. No real people's faces. If the idea uses one, offer an original version in one line and carry on.
2. **Never spend credits without a clear yes.** Say what it costs first, using a live price (Runway's `estimate_cost`), never one from memory. One yes pays for one thing.
3. **Nobody is really hurt.** Danger is thrilling, big and funny. No blood, no weapons used on people.
4. **Talk to the person in the language they write in.** Write every image and video prompt in English. Keep spoken lines in the language they choose.
5. **Be honest.** Say what is weak. If you can't see a picture or hear a sound, say so.

## Step 1: three questions
Ask all three in one message, in this form, and nothing else. Skip any that the first message already answers. If they say "you decide", choose 30 seconds, two characters, no dialogue.

1. **How long should the video be?** 5, 10, 15 or 30 seconds, or longer?
2. **How many characters should it have?** One hero, or two or three together?
3. **Do the characters speak?** If yes, in which language?

Fill every other gap yourself and say it in one line: 16:9 (9:16 if they say Reel or Short), daylight, and a place that suits the idea.
If there is no idea yet, ask for one line first.

## Step 2: the two agents
Make a folder for the story, `3d-stories/<short-name>/`, and write `brief.md` in it: the idea in the person's own words, the three answers, what you assumed.

Now start **two separate agents** with your Agent tool (called Task in some versions). They share one file, `talk.md`, and answer each other in it.

| Agent | Instructions | Job |
|---|---|---|
| **Storyteller** | `agents/storyteller.md` | Pitches three ideas, writes the story, defends it or fixes it |
| **Director** | `agents/director.md` | Has seen a thousand boring films. Attacks the story shot by shot, and only passes what it would watch twice |

Run the conversation like this:
1. Start the **Storyteller**: "Read `<skill folder>/agents/storyteller.md` and `<story folder>/brief.md`. This is round 1. Write your turn in `talk.md`." Wait for it.
2. Start the **Director**: "Read `<skill folder>/agents/director.md`, `brief.md` and `talk.md`. This is round 1. Write your turn in `talk.md`." Wait for it.
3. Send the **same** Storyteller back in for round 2 (use SendMessage if you have it, or start a new one with the same words: `talk.md` holds everything it needs). It must answer every note: fix it, or say why not.
4. Then the Director again. Go on until the Director writes `VERDICT: PASS`. **Three rounds at most.** If there is still no pass, take the last version and tell the person what the Director was not happy with.

They must be two agents, not one agent playing both: a writer who marks their own work always passes it. Only if you have no Agent tool, do both jobs yourself, one after the other, still writing every turn in `talk.md`, and say so.
Never tell an agent what the other one "should" say. Give real paths. While they work, tell the person in one line who is speaking.

## Step 3: show the plan
Read the passed version in `talk.md`, then write the prompts with `references/prompts.md`. Look at `references/examples.md` first: it holds a finished film with its complete prompts. Put the Director's last filming notes into the prompts, in the shots they are about.
Save everything in the story folder and show it in this order, short:
1. **Shot plan, N seconds**: one row per shot, time and what happens, in plain words
2. **Your story**: two or three sentences, and the one question that keeps people watching
3. **What the two agents argued about**: two lines, and that the whole talk is in `talk.md`
4. **Storyboard prompt**, in a code block → `storyboard-prompt.txt`
5. **Character prompt**, in a code block → `character-prompt.txt`
6. **Video prompt for Seedance 2.6**, in a code block → `video-prompt.txt` (longer than 30 seconds: one per scene, `video-prompt-1.txt`, `-2` …)

Under the prompts, say in one line: make the character picture first, because the storyboard and the video both need it.

Then ask what they want to change.

## Step 4: changes
"Panel 2 feels too calm" means change panel 2 and leave the rest word for word the same. Give back only the new part, plus the matching shot in the video prompt (the panel list says which shot it is), and save both. If the change touches the ending, the twist or who the characters are, send it through the two agents for one more round first.

## Step 5: make it on Runway
Every story needs two pictures before the video: the characters, then the storyboard. (Three when one character is enormous.)
**With the Runway connector** (search your tools for "runway"; use only Runway's own tools): offer to do it. Say the price of the pictures, then make the character picture with Nano Banana 3, check it with `references/checks.md`, and make the storyboard with the character picture as its reference. Show both. After they approve, give the price of the Seedance 2.6 video, wait for the yes, and generate once with the pictures as references. 720p is enough for a first look.
**Without it**, tell them:
1. On Runway pick **Nano Banana 3**. Paste the character prompt, generate.
2. Add that picture as a reference, paste the storyboard prompt, generate.
3. Pick **Seedance 2.6**. Upload the character picture (or pictures) and the storyboard as references, in the order written above the video prompt. Paste the prompt, set the length and shape, generate.

When a clip is on this computer, run `python3 scripts/film.py sheet clip.mp4` and check it with `references/checks.md`.

## Step 6: longer than 30 seconds
Seedance 2.6 makes 4 to 30 seconds at a time. For a longer story, divide it into scenes of 15 to 30 seconds. Every scene ends on a new question and the next one opens inside the answer. Repeat the style, character and place words exactly the same in every scene prompt, and use the same character picture.

When the clips are back, **you edit them into one film**:
```
python3 scripts/film.py join scene1.mp4 scene2.mp4 -o film.mp4
```
- Cut dead time at a scene's start or end: `scene1.mp4@0.4-14.2`
- Add music if they give you a track: `--music song.mp3` (it dips under the film's own sound)
- It evens out the size, the frame rate and the loudness. It needs `ffmpeg`. If it is missing, help them install it, after asking.

Then run `sheet` on the finished film, look at every join, and tell them what you would cut.

## Files
- `agents/storyteller.md`, `agents/director.md`: the two agents
- `references/story.md`: what holds people, and the shape for each length. Both agents read it
- `references/prompts.md`: the character, storyboard and video prompt, part by part
- `references/checks.md`: what goes wrong, and the words that fix it
- `references/examples.md`: a finished 27-second film, with its full prompts
- `scripts/film.py`: `join` clips into one film, `sheet` to look at a video as pictures
