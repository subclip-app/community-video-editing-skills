---
name: speech-motion-edit
description: Speech motion edit by Siddhant Agrawal (@siddhantt.ai). Turns 25 to 35 seconds of a real speech into a 9:16 reel where black and white cut-out photos act out each spoken word, exactly one thing per shot is red, set-up words are small and the key word is twice as big, and the speaker stays cut out on screen in sync with the voice. Four prompts - find the best part, plan the shot list, build the edit as a seek(t) page, then sound and render - plus rules for editing a real person. Use for a speech edit, a kinetic typography speech video, a motivational speech video, "make this speech into a reel", or "like the Obama speech edit".
---

# Speech motion edit

Siddhant Agrawal's free guide, copied unchanged: its text in [siddhantt/](siddhantt/) and the PDF in [examples/siddhantt/](examples/siddhantt/Speech-Edit-Guide-by-siddhantt.ai.pdf). It has six style rules, five examples of how a line became a picture, four copy-paste prompts and a troubleshooting list.

## The six rules

1. **One red thing.** Everything else is black, white or cream. Palette: cream #E9E7DD, near-black #12110F, white #FBF9F3, red #C4082E.
2. **Real photos.** Real pictures graded to strong black and white. No cartoon icons, no 3D toys.
3. **One idea per line.** A new picture every 1 to 2 seconds, one action each.
4. **Things move alone.** Cut the object out so it can fall, open, snap or break by itself.
5. **Big and small type.** Set-up words thin and small, the key word bold and about twice as big, each word on the frame it is spoken.
6. **The speaker stays.** The person is on screen for at least half of the video, spread from start to end.

## Run it

1. **The speech.** Pick 25 to 35 seconds with things and actions in it. Use only footage you may use: your own recording, or an official US government video. Whole sentences only, in the original order, never a changed meaning. His prompt 1.
2. **The shot list.** One row per shot with the picture, the moving part, the one red thing, the background, where the speaker is and the sound. Free-licence photos only, with a credits file. Wait for an OK. His prompt 2.
3. **The build.** One page where the picture is a pure function of time, seek(t), 1080x1920 at 60 fps. Speaker cut out frame by frame, lips never moving in silence, nothing over the face. Red circle wipes and hard cuts on strong words. End card: who, when, where, "shortened". His prompt 3.
4. **Sound and render.** One sound per visible action, music under the voice, about -14 LUFS, peak under -1 dB. Transcribe the mix to check every word, then render. His prompt 4.

## Editing a real person

His four rules hold in every run: do not clone the voice, do not change the face or make them do what they did not do, do not cut a sentence so it means something else, and end with who said it, when, and that it is shortened. Never write that the speaker supports you.

## Reference

Our own test, made in Subclip: [examples/test-speech-motion-make-one-cant.mp4](examples/test-speech-motion-make-one-cant.mp4), two shots in one HyperFrames layer with a local voice line ("Make one. And don't let anyone tell you, you can't."). Shot 1: a handheld console photo, cut out with Subclip's free background removal, flies in as two halves, snaps together on "one" and turns red. A red circle wipes to shot 2: a bronze statue cut out the same way, the small words land as they are spoken, CAN'T lands on the strongest word and its red 'T falls off. Black and white photos, one red thing per shot, no AI model and no real person's likeness. Notes and credits: [examples/test-speech-motion-notes.txt](examples/test-speech-motion-notes.txt).

## In Subclip

Read [SUBCLIP.md](SUBCLIP.md): cut the speech with Subclip's transcript tools, cut out the speaker and the objects with background removal, build each shot as a HyperFrames layer, and mix and check the sound in Subclip.

The format this copies: [Siddhant Agrawal's speech edit reel](https://www.instagram.com/p/DhZ4kyPTQWU/) and his account [@siddhantt.ai](https://www.instagram.com/siddhantt.ai/). His paid Motion Graphics Toolkit is linked from his guide; it is not part of this skill.

Original guide: "How to turn a speech into this edit, with Claude" by Siddhant Agrawal ([@siddhantt.ai](https://www.instagram.com/siddhantt.ai/)), from [his reel](https://www.instagram.com/p/DhZ4kyPTQWU/). License not stated, copied unchanged with credit.
