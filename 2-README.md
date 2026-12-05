# Agent Office

A 3D animated office where a company of AI agents works, walks and talks.

- Top-down office with coloured department zones, desks, a glass-walled meeting room and a CEO office
- Rigged, animated characters who sit at their desks typing, get up when called, walk to the meeting room and talk to you there
- Call buttons with a rank hierarchy: not everyone can summon everyone
- Three brain modes: built-in offline role-play responder, any OpenAI-compatible `/chat/completions` endpoint, or a local Ollama model. Chosen in Settings, stored in your browser's localStorage only - no keys in the code
- Built with React, Vite, three.js and React Three Fiber

Open the page and try: "call the CTO" - then just talk.

The deployed `index.html` is a single self-contained file; the 3D character model loads from a CDN.
