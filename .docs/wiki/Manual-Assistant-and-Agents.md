# Manual: The Assistant and Agents

FormPublisher's own Assistant, the agent dock, and outside agents that drive FormPublisher for you. Back to [[User-Manual]].

## The Assistant

The Assistant runs FormPublisher's own commands (the ones in the menus) when you ask in words, through a language model provider you choose. It is off until you turn it on.

1. Open Preferences, **Providers**.
2. Pick a provider: OpenCode, OpenCode Go, Anthropic, OpenAI, xAI, Google, OpenRouter, Ollama, LM Studio, or **Add Your Own...** for any OpenAI-compatible address.
3. Set its **Model** (type it, or **List Models** to pick from the provider's list) and its key (**Save Key**; **Remove Key** takes it away).
4. Tick **Turn on the Assistant**.
5. Open it with **View > Assistant** (it is also a tab of the agent dock), type a request and press **Send**.

Keys go to your system's password store, or to an encrypted file readable only by you where there is none. They never go into a settings file and are sent only to the provider you chose.

## The agent dock

**View > Agent Dock** (Mod+J), the titlebar button or the command palette opens the dock at the bottom, or at the right in a window at least 960 px wide.

| Tab | What it is |
| --- | --- |
| Shell | A terminal on this computer |
| Claude Code, Codex, OpenCode, Grok Build, Cursor, Antigravity | Shown when the program is on this computer; each starts with FormPublisher's tools connected, so it can import, check, build and prepare for you |
| Ollama | Runs the model chosen for Ollama in Preferences, Providers |
| Assistant | The Assistant above |

A program that is not installed gets an **Install** button in the dock's More agents menu: it opens a tab that shows the maker's own install command and runs it, then opens the program. The ask line under the tabs hands a request to Claude Code.

## Outside agents

Agents outside the window (Claude Code in a folder, Codex, Cursor, Antigravity, OpenCode) can use FormPublisher's command line and MCP server. What an agent does appears in the open window at once. Some steps stay with you: deleting from the Trash for good, restoring to a place you name, and exporting or importing a signing key. The live-site check runs for an agent only when you asked for it.

Setting them up is for developers: see [[Agents-and-MCP]].

## On Android

The dock has three tabs on Android: the Assistant, Ollama (a server reached by its address, checked from the tab) and Termux agents (Claude Code, Codex, OpenCode and Grok Build running inside Termux). There are no terminal tabs ([[Manual-Android-and-Touch]]).

## Related

[[Manual-Settings]] · [[Manual-Keyboard-Shortcuts]]
