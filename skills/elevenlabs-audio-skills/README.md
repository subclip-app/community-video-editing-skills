Original skills by <a href="https://elevenlabs.io" rel="nofollow">ElevenLabs</a>: <a href="https://github.com/elevenlabs/skills" rel="nofollow">elevenlabs/skills</a>, MIT, copied unchanged with credit.

# ElevenLabs audio skills: speech, sound effects, music and dubbing

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install elevenlabs-audio-skills`
<!-- cli:end -->

The official ElevenLabs skills for agents: text to speech, speech to text, sound effects, music, voice changing, voice isolation, dubbing, realtime and conversational voice agents, plus API key setup and migration guides. They call the ElevenLabs API with your own key. Inside Subclip you can make the same kinds of audio without a key: ElevenLabs voices through `generate_speech`, music through `generate_music` and sound effects from the public library.

This is the ElevenLabs skills repository, copied unchanged into [elevenlabs/](elevenlabs/) under MIT, apart from its repository maintenance folder `.agents/`. Our fork: [subclip-app/elevenlabs-skills](https://github.com/subclip-app/elevenlabs-skills).

## Skills in this pack

- **Text To Speech**: speech from text with ElevenLabs voices and models.
- **Speech To Text**: transcription with ElevenLabs Scribe.
- **Sound Effects**: sound effects from a text description.
- **Music**: music generation.
- **Voice Changer**: change a recording to another voice.
- **Voice Isolator**: separate a voice from noise and music.
- **Dubbing**: dub a video into other languages.
- **Realtime**: realtime speech and transcription.
- **Agents**: conversational voice agents.
- **Speech Engine**: choosing and tuning speech models.
- **Setup Api Key**: set up an ElevenLabs API key.
- **Onboarding**: first steps with the ElevenLabs API.
- **Migration**: move to newer ElevenLabs APIs.

## Our test

Three of these skills run through Subclip on one short script: a voiceover on ElevenLabs v3, a cork pop with fizzy bubbles on ElevenLabs Sound Effects and an upbeat 118 BPM beat on ElevenLabs Music. [Watch it with sound](examples/audio-skills-reference.mp4) (20 s) or see [one frame per second](examples/audio-skills-reference-sheet.jpg). The waveform under the playhead is the real audio, and the captions follow the voice word by word. The [silent preview](preview.mp4) was edited in Subclip from it. The audio cost 7.5 credits.

## Install

In Subclip: **Skills > Add skill**, paste `https://github.com/subclip-app/community-video-editing-skills/tree/main/skills/elevenlabs-audio-skills`. In Claude Code, Codex or Cursor: `npx @subclip/community-skills install elevenlabs-audio-skills`.

## Try it

- "Write and voice a 30 second narration in a calm British voice."
- "Make a whoosh and a soft impact for this cut."
- "Dub this clip into Spanish."

## What is inside

- `SKILL.md`: picks the right skill for the job and explains how to run it in Subclip.
- `SUBCLIP.md`: written by Subclip, the steps to generate, cut and export with the models the skills name.
- `elevenlabs/`: the original repository files, unchanged.

No API keys are needed inside Subclip, and the agent quotes credits before any generation.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/audio-skills-reference.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/elevenlabs-audio-skills/audio-skills-reference.gif?v=2" alt="Test output: a 20 s voice, sound effect and music demo. Models: ElevenLabs v3, ElevenLabs Sound Effects, ElevenLabs Music." width="480"></a><br><sub>Test output: a 20 s voice, sound effect and music demo. Models: ElevenLabs v3, ElevenLabs Sound Effects, ElevenLabs Music. <a href="examples/audio-skills-reference.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/audio-skills-reference-sheet.jpg" alt="Test output, one frame per second: the waveform scrolls under the playhead with word-timed captions and skill labels." width="720"><br><sub>Test output, one frame per second: the waveform scrolls under the playhead with word-timed captions and skill labels.</sub></p>

<p align="center"><sub>Made in Subclip with these skills: a voiceover on ElevenLabs v3, a cork pop on ElevenLabs Sound Effects and a 10 s beat on ElevenLabs Music. 7.5 credits for audio.</sub></p>

<!-- examples:end -->
