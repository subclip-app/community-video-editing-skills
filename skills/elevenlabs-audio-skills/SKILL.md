---
name: elevenlabs-audio-skills
description: Official ElevenLabs skills: text to speech, speech to text, sound effects, music, voice changer, voice isolator, dubbing, realtime and conversational agents. Use when someone wants to build with the ElevenLabs API, or wants speech, sound effects, music or dubbing for a video; inside Subclip, use its built-in ElevenLabs voices and music first.
---

# ElevenLabs audio skills: speech, sound effects, music and dubbing

The official ElevenLabs skills for agents: text to speech, speech to text, sound effects, music, voice changing, voice isolation, dubbing, realtime and conversational voice agents, plus API key setup and migration guides. They call the ElevenLabs API with your own key. Inside Subclip you can make the same kinds of audio without a key: ElevenLabs voices through `generate_speech`, music through `generate_music` and sound effects from the public library.

## Pick a skill

- **Text To Speech** ([elevenlabs/text-to-speech/SKILL.md](elevenlabs/text-to-speech/SKILL.md)): speech from text with ElevenLabs voices and models.
- **Speech To Text** ([elevenlabs/speech-to-text/SKILL.md](elevenlabs/speech-to-text/SKILL.md)): transcription with ElevenLabs Scribe.
- **Sound Effects** ([elevenlabs/sound-effects/SKILL.md](elevenlabs/sound-effects/SKILL.md)): sound effects from a text description.
- **Music** ([elevenlabs/music/SKILL.md](elevenlabs/music/SKILL.md)): music generation.
- **Voice Changer** ([elevenlabs/voice-changer/SKILL.md](elevenlabs/voice-changer/SKILL.md)): change a recording to another voice.
- **Voice Isolator** ([elevenlabs/voice-isolator/SKILL.md](elevenlabs/voice-isolator/SKILL.md)): separate a voice from noise and music.
- **Dubbing** ([elevenlabs/dubbing/SKILL.md](elevenlabs/dubbing/SKILL.md)): dub a video into other languages.
- **Realtime** ([elevenlabs/realtime/SKILL.md](elevenlabs/realtime/SKILL.md)): realtime speech and transcription.
- **Agents** ([elevenlabs/agents/SKILL.md](elevenlabs/agents/SKILL.md)): conversational voice agents.
- **Speech Engine** ([elevenlabs/speech-engine/SKILL.md](elevenlabs/speech-engine/SKILL.md)): choosing and tuning speech models.
- **Setup Api Key** ([elevenlabs/setup-api-key/SKILL.md](elevenlabs/setup-api-key/SKILL.md)): set up an ElevenLabs API key.
- **Onboarding** ([elevenlabs/onboarding/SKILL.md](elevenlabs/onboarding/SKILL.md)): first steps with the ElevenLabs API.
- **Migration** ([elevenlabs/migration/SKILL.md](elevenlabs/migration/SKILL.md)): move to newer ElevenLabs APIs.

Open the skill that fits the job and follow it exactly. Ask the creator for anything it needs before you spend credits.

## In Subclip

Read [SUBCLIP.md](SUBCLIP.md). These skills call the ElevenLabs API with the creator's own key. Inside Subclip, prefer the built-in route, which needs no key: `get_voice_samples` and `generate_speech` for ElevenLabs voices, `generate_music` for music, `search_public_audio` for sound effects, and Subclip dubbing for translated voice tracks. Ask before asking the creator for an ElevenLabs key, and never put a key in a file or the chat.

## Reference

- [examples/audio-skills-reference.mp4](examples/audio-skills-reference.mp4): our own test of three of these skills in Subclip, 20 s with sound. A voiceover on ElevenLabs v3 (voice Rachel), a cork pop on ElevenLabs Sound Effects and a 10 s beat on ElevenLabs Music, shown as a scrolling waveform with word-timed captions. 7.5 credits for the audio.
- [examples/audio-skills-reference-sheet.jpg](examples/audio-skills-reference-sheet.jpg): the same video, one frame per second.
- [preview.mp4](preview.mp4): the silent 16:9 preview, edited in Subclip from that video.

Original skills: [elevenlabs/skills](https://github.com/elevenlabs/skills) by ElevenLabs, MIT, copied unchanged with credit.
