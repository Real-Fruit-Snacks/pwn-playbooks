# pwn-playbooks

Playbooks for pwn-broker: read into the note, fill in, run

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/assets/panel-dark.svg">
  <source media="(max-width: 640px)" srcset="docs/assets/panel-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/cover-dark.svg">
  <img src="docs/assets/cover-light.svg" alt="Pwn Playbooks. A mountain valley and a small orange tent unfold from a pop-up book." width="100%">
</picture>

```text
forest/dc01 > tool install playbooks
  ok    playbooks 2026.12.18 installed (166 playbooks)
  read  :Pb <name>      in the note window
  list  playbook list   at the prompt
```

- **166 focused Kali/HTB playbooks:** Organized by phase (`01-checklists` through `09-bof`), each written as the exact checks and commands run on a box.
- **Scoped vim fill-in:** `:Pb <name>` reads a playbook into [pwn-broker](https://github.com/Real-Fruit-Snacks/pwn-broker)'s note window with a vim run block that substitutes only that playbook's placeholders (`<TargetIP>`, `<Domain>`, etc.).
- **Versioned like a tool:** Packaged in [pwn-shop](https://github.com/Real-Fruit-Snacks/pwn-shop) with SHA-256 checksums, validated by `build.py check` and real vim tests in CI, and removed cleanly at `finish`.
- **Standalone compatible:** Unzip any [release](https://github.com/Real-Fruit-Snacks/pwn-playbooks/releases) and `:r playbooks/<phase>/<name>.md` in any vim session without `pwn-broker`.

## Pwn handbook

[Broker](https://real-fruit-snacks.github.io/pwn-broker/) · [Term](https://real-fruit-snacks.github.io/pwn-term/) · [Shop](https://real-fruit-snacks.github.io/pwn-shop/) · **Playbooks** · [Report](https://real-fruit-snacks.github.io/pwn-report/)

Use [pwn-term](https://real-fruit-snacks.github.io/pwn-term/#downloads) for side-by-side local shells on Windows or Linux.

## Documentation

- [Project Page (pwn handbook)](https://real-fruit-snacks.github.io/pwn-playbooks/)
- [Usage, Kali Dependencies, Vim Run Block & All 166 Playbooks](docs/PLAYBOOKS.md)
- [Placeholder Reference](placeholders.toml) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](https://github.com/Real-Fruit-Snacks/pwn-playbooks/security/policy)
- [Issues](https://github.com/Real-Fruit-Snacks/pwn-playbooks/issues): questions and bug reports

## Reporting an issue

Keep personal details and private system names out of public reports.
Check screenshots for account details before sharing them.
Use the [security policy](https://github.com/Real-Fruit-Snacks/pwn-playbooks/security/policy) for sensitive reports.

For layout problems, include the operating system, browser and display scale.
A screenshot with sample data is usually enough.

## Licence

Playbooks and docs are [CC BY 4.0](LICENSE). `build.py`, tests, `docs/art/`, and page scripts/styles are [MIT](LICENSE-CODE). The PowerShell one-liner in the shells playbook is [Nishang](https://github.com/samratashok/nishang)'s, under [GPL-3.0](LICENSE-GPL-3.0). The page's fonts use the [SIL Open Font License](docs/fonts/OFL.txt).
