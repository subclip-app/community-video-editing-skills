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
