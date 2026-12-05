# Category B: partially recovered prompts

**None.** Every message the user typed in the token-saver session was recovered in full (all six pages of the
session's event log were read, from the first event on 2026-10-20 07:00:43 to the last on 2026-11-26).

Two items are *partial* in a different sense and are recorded here for completeness:

| Item | What is recovered | What is missing |
|---|---|---|
| The user's screenshot of their Terminal after installing (2026-10-22 16:43:51) | The caption "this is what i'm seeing" and Claude's description of it ("Done.", "Vision OK", a Swift type warning, "ffmpeg not found") | The image itself was not transcribed |
| The two delivered zip files | Their full contents (rebuilt file by file from the tool calls), and the v1 SHA-256 values reported then (`b37ef256…` and, after a rebuild, `c9fc1191…`) | The zip containers themselves; a rebuilt zip will have a different checksum because zip stores timestamps |
