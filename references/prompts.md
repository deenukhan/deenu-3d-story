# The three prompts

Write them in English. Use the **same words** for the style, each character and the place in all three. Models copy words, so a second description of the same thing makes a second thing.

## 1. Character prompt (Nano Banana 3, 16:9, 2K)
```
A clean character design sheet for an original 3D animated family film, wide 16:9, plain light grey studio background. High-end 3D computer animation: soft glowing skin, very large expressive eyes, rounded shapes, richly detailed hair, fur and cloth.
Left to right, each one full body, standing, facing us:
1. [NAME: age or size, face, skin, hair or fur, eyes, clothes with colours, the one object they always carry]
2. [...]
Below, smaller: [the important object] from the side.
[N] characters only, shown at their true sizes next to each other. Everyone is clearly different in shape, height and main colour. Completely original designs that resemble no existing film, series or game character. No text, no letters, no numbers, no logos, no watermark.
```
If one of them is enormous, make a second picture for it with the hero beside its foot. Put both prompts in `character-prompt.txt`, labelled "Picture 1" and "Picture 2". The storyboard prompt then uses both as references, and so does the video: Image 1 = the heroes, Image 2 = the enormous one, Image 3 = the storyboard.

## 2. Storyboard prompt (Nano Banana 3, with the character picture as reference)
```
A storyboard for an original 3D animated family film: a clean grid of [4, 6 or 9] equal panels with thin white gaps, read left to right and top to bottom. Every panel is a finished full-colour 3D film frame in [16:9 / 9:16], not a sketch. The characters look exactly like the reference picture in every panel.
PANEL 1: [camera, who, what happens, face, light]
PANEL 2: ...
PLACE: [the place words]. Bright midday sun, vivid colours, faces large and readable. No text, no letters, no numbers, no arrows, no speech bubbles, no logos.
```

**More shots than panels?** Never go over 9 panels: small panels lose the faces. Choose the shots that show a new view, the stop, the choice, the twist and the last picture. Under the prompt write which shot each panel is ("Panel 4 = shot 5"), and put the same list in the REFERENCES part of the video prompt.

## 3. Video prompt (Seedance 2.6)
Above the code block write the settings: length, shape, and which pictures to upload in which order. They are not part of the prompt: put them in `settings.txt`, so `video-prompt.txt` can be pasted whole.
Order of the parts:
```
STYLE: High-end 3D computer-animated family feature film, fully three-dimensional characters and world: [materials]. Bright, clear midday sun in every shot, vivid saturated colours, bright readable faces, crisp short shadows. [16:9], real-time speed. Big clear poses, snappy cartoon reactions. Nobody is ever hurt.
[N] separate shots joined by instant HARD CUTS exactly at the times below. Every cut changes both the shot size and the angle. No dissolves, no split screen, no text, letters, numbers or logos anywhere in the picture.

REFERENCES: Image 1 = [names], for face, body and clothes only; never the grey background or the sheet layout. Image 2 = the storyboard, for shot order, framing and light only; never show the grid, the gaps or the panels. [Panel 1 = shot 1, panel 2 = shot 3 …, only if there are fewer panels than shots.]

CHARACTERS, the same in every shot:
[NAME: the same words as in the character prompt]. [Where they always are: "He always sits in her backpack."]
There is exactly one [NAME] and one [NAME].
[THE IMPORTANT OBJECT]: one, how it looks, who holds it and in which hand.
PLACE: [the place words]
DIRECTION: [the chase always travels from right to left. The hero is always ahead on the left.]

SHOTS ([N] seconds total):
Shot 1 (0.0-2.2 s): [camera height and move]. In the very first instant [the danger]. [Hero's reaction.]
Shot 2 (2.2-4.0 s): HARD CUT. [...]

SOUND: 0.0 s [...]. 2.2 s [...]. Only natural sounds and wordless voices. No music.
THE SAME IN EVERY SHOT: [a short list of what must not change]
```
- **An object that changes hands:** in every shot where it is seen, say who has it ("the kite is in the cloud's mouth"). Take it from WHERE THINGS ARE in the passed story. Two important objects: describe each one once.
- **A direction that changes:** give it with times ("left to right until 27.6 s, then right to left") and repeat it inside the shot where it turns.
- One main action per shot, 1.5 to 3.5 seconds each. Use "in the very first instant" in shot 1, or the first half second is wasted.
- Say where everybody is, and which way they face.
- Say what the eyes look at. It tells the story better than any word.
- Spoken line: `SURI says in Hindi: "…"`, once, inside its shot. Then add "Only the speaking character's mouth moves."
- 4,000 to 8,000 characters is normal. The most the model takes is 15,000.
- Leave music out and add it in the edit. Then it never jumps between scenes.
- Never compare a body part with a round object ("cheeks like two oranges"): the model draws the object.

## Longer stories
Write one video prompt per scene. Copy STYLE, CHARACTERS and PLACE word for word. Start each scene with one line: "This scene continues directly from: [last picture of the scene before]." Say what is broken, wet or lost, and that it stays that way.
