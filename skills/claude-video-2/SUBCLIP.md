# Run these skills in Subclip

Written by Subclip, not by Jack Roberts. Their files in [claude-video/](claude-video/) are unchanged.


Claude Video renders on the creator's computer with Node and FFmpeg, so it runs in a coding agent (Claude Code, Codex, Cursor), never silently: ask before installing or running anything. Bring the rendered video into Subclip with `import_external_media`, then add a voice with `generate_speech`, music with `generate_music`, captions with `transcribe_project`, check frames with `get_timeline_contact_sheet` and export with `export_video`. Inside Subclip with no command line, rebuild a scene as a HyperFrames layer with `add_runtime_layer` instead.
