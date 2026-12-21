# Stack

Personal skills for Codex and Claude Code. Each skill lives in
`skills/<name>/SKILL.md`. Add references, scripts, or assets beside that file
when the skill needs them. Keep agent-specific settings in the same skill
directory, such as `skills/api-diff/agents/openai.yaml` for Codex.

| Skill | Use it to |
| --- | --- |
| [api-diff](skills/api-diff/SKILL.md) | Post OpenAPI and AsyncAPI changes on a pull request. |
| [browser-check](skills/browser-check/SKILL.md) | Validate a change in Firefox and Chromium. |
| [orchestrate](skills/orchestrate/SKILL.md) | Split the M1 section of `PLAN.md` into small pull requests with T3 Code. |
| [status](skills/status/SKILL.md) | Show local and Tailscale service availability and Git status. |
| [verify-mitmproxy-captures](skills/verify-mitmproxy-captures/SKILL.md) | Verify expected HTTP(S) requests in existing local mitmproxy captures. |

## Install

From a permanent checkout, run with Python 3 as your normal user.

```bash
python3 install.py --target both --dry-run
python3 install.py --target both
```

`--target codex` (the default) links each skill under `~/.agents/skills`.
`--target claude` links to `~/.claude/skills`, or to the `skills` directory under
`CLAUDE_CONFIG_DIR` if set. The installer leaves existing entries in place and
reports conflicting paths before creating links. Keep the checkout in place so
the links keep working.

Start a new local agent session after installing. In Codex, mention the skill
with a dollar sign, for example `$browser-check`. In Claude Code, use
`/browser-check`. Invoke `api-diff` explicitly and provide the pull request.
Each workflow uses the tools and permissions available in that session.

See the [Codex skills guide](https://developers.openai.com/codex/skills) and
[Claude Code skills guide](https://code.claude.com/docs/en/skills) for discovery
and invocation details.

## Bootstrap with dotfiles

After applying [dotfiles](https://github.com/g-ongenae/dotfiles), run this block
or add it to your machine bootstrap. It needs Git, Python 3, and a GitHub SSH
key with access to this private repository. Set `STACK_DIR` to reuse an
existing checkout.

```bash
stack_dir="${STACK_DIR:-${XDG_DATA_HOME:-$HOME/.local/share}/stack}"
{ [ -e "$stack_dir/.git" ] || git clone git@github.com:g-ongenae/stack.git "$stack_dir"; } &&
    python3 "$stack_dir/install.py" --target both
```

For updates, run `git -C "$stack_dir" pull --ff-only`. The symlinks pick up edits
to existing skills. Rerun the installer when adding skills. If a skill is
renamed or removed, unlink its old entry from the agent's skills directory.

## License

[MIT](LICENSE)
