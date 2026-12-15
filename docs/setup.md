# Set up Learning Workflow

Install the **whole repository as one directory named `learning-workflow`**. The top-level `SKILL.md` routes to the bundled skills by relative path. No separate commands or registrations are required for those skills.

The examples use a POSIX shell and a GitHub account with access to the repository. Choose one location per host. If the destination already exists, inspect it first and update that checkout deliberately. Do not nest a second clone inside it.

## Codex

The [official skills guide](https://developers.openai.com/codex/skills/) documents user skills under `~/.agents/skills` and repository skills under `.agents/skills` from the working directory up to the repository root. The entry file supplies the required YAML name and description. Explicit invocation is the most predictable way to start.

```sh
mkdir -p "$HOME/.agents/skills"
gh repo clone J030104/learning-workflow "$HOME/.agents/skills/learning-workflow"
```

Already have a checkout elsewhere? If Codex already lists it, use it in place. Otherwise, Codex supports linking the skill folder. From the repository root, use this **instead of cloning**.

```sh
mkdir -p "$HOME/.agents/skills"
dest="$HOME/.agents/skills/learning-workflow"
if [ ! -e "$dest" ] && [ ! -L "$dest" ]; then
  ln -s "$PWD" "$dest"
fi
```

Open the course workspace. In the CLI or IDE, type `$` to select the skill or use `/skills`. Restart Codex if the change has not appeared. Try `$learning-workflow Resume at the last unresolved example.`

## Claude Code

The [official skills guide](https://code.claude.com/docs/en/skills) documents personal skills under `~/.claude/skills` and project skills under `.claude/skills`. The directory and frontmatter name agree, so the direct command is `/learning-workflow`. The description also supports automatic selection.

```sh
mkdir -p "$HOME/.claude/skills"
gh repo clone J030104/learning-workflow "$HOME/.claude/skills/learning-workflow"
```

Start Claude Code in the course workspace and type `/learning-workflow Explain this figure, then let me try.` If using both hosts with separate checkouts, update each from the same revision. Both should open the same course folder for shared progress.

## Operating boundaries

- Voice input and playback come from the host. Text works with the same instructions.
- The assistant needs read access to the selected materials and write access only to the intended course notes for persistence. Avoid two simultaneous writers to one course.
- The optional [inventory helper](../scripts/inventory.py) uses Python 3.9+ with the standard library. It prints up to 60 metadata rows per page, with a count and next offset. It never interprets coverage. Without Python or shell access, the assistant uses available file tools.
- No Atlas installation, account integration or API key is required for the teaching workflow. Course content remains subject to the host's data handling and workspace permissions.
