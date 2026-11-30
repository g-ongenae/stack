---
name: status
description: Use when the user ask you the status of the services served on this machine.
---

The user is asking for the status of all the web services running on this machine.

Show the result in a table:

- project name
- local url + emoji of the state
- tailscale url + emoji of the state
- diff with origin/HEAD
- buttons: stop, update, [re]start, view/open PR

All URLs should be clickable.

Emoji of the state:

- ✅ => available
- ⚙️ => in deployment, will be available soon
- ❌ => unavailable

Diff with origin/HEAD:

- 0 in green, (on hover) up to date, the button update is not necessary here
- -X in red, (on hover) behind by X, the button update should be present here
- +X in orange, (on hover) local changes not merged yet, the button view/open PR should be present here

Buttons effect:

- ⏸️ stop: stop the server
- ⏭️ update: do a git pull and restart the server (some might need more step than others)
- ⬆️ open the PR: open the already existing pull request for current diff on GitHub
- 🆕 create a new PR: create the pull request for the current diff on GitHub
- ▶️ start: start the server
- 🔄 restart: restart the server at the same commit
