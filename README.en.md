# Storybook Calendar Gift

[简体中文](README.md) · [Skill instructions](.agents/skills/storybook-calendar-gift/SKILL.md)

Turn a familiar gesture into twelve illustrated stories for a personal desk calendar, with space to stamp each day. In the fictional sample, Sui folds the tip of her paper swallow’s left wing twice. In January the extra fold helps it fly out of the window. In December she recognizes the swallow a friend sends back by that same crease.

![Illustrations from the fictional paper-swallow calendar](examples/fictional/annual-2027/全年插画一览.jpg)

## Use it in Codex

Clone this repository and open its root in Codex. The skill lives in `.agents/skills/storybook-calendar-gift/`. To use it in another project, copy that entire skill folder into the project's `.agents/skills/` directory. The bundled instructions, sample stories, and calendar labels are in Chinese.

```text
Use $storybook-calendar-gift to make a fictional sample page for a 2027 desk
calendar. The protagonist collects fallen leaves and draws maps for them.
There are no photos and the birthday is unconfirmed.
```

For a real gift, start by telling Codex who it is for. It will ask about a moment that reminds you of them, follow up on your answers a few questions at a time, and check its understanding with you before proposing a sample page. Keep approved photos, the completed questionnaire, and finished artwork in a separate local folder outside the project and all Git worktrees. Start with an object illustration or a placeholder when photos are unavailable. Leave an unconfirmed birthday blank.

The default is a fairy tale in which something impossible grows out of the recipient’s everyday life. Approved photos help the character keep a familiar expression. Review the likeness and painting style in the character study. Then read one illustrated month and decide whether the magic and the character’s response feel right. Approve both before expanding the book. You can also ask for a realistic story.

For a full calendar, each reply carries the project forward. Review the sample page, request a specific revision or approve the direction, then review all twelve months in the assembled digital proof. Print work continues from that proof once the physical specifications are available.

## Run the fictional examples

Run these commands from the repository root. Both rendering scripts use only the Python 3.9+ standard library. They produce self-contained HTML with embedded images that you can open offline. Illustration is a separate creative step; the commands below use the supplied artwork.

```sh
python -B .agents/skills/storybook-calendar-gift/scripts/month_page.py --check-year 2027
python -B .agents/skills/storybook-calendar-gift/scripts/month_page.py examples/no-photo/may.json examples/no-photo/preview.html --fictional
python -B .agents/skills/storybook-calendar-gift/scripts/year_book.py examples/fictional/annual-2027/book.json examples/fictional/annual-2027/preview.html --fictional
```

Open the resulting `preview.html` in each example folder. The first shows a May page with a placeholder and no birthday mark. The second contains a cover and twelve illustrated months. Choose a new output filename each time, in the same directory as the input JSON. Use `--fictional` only for entirely invented material. For a real gift, use its separate local folder and omit the flag.

## Customize and review

| Task | Guide |
| --- | --- |
| Gather material and confirm permissions and dates | [Blank questionnaire](.agents/skills/storybook-calendar-gift/references/intake.md) |
| Turn an interest or habit into a scene | [Creative direction](.agents/skills/storybook-calendar-gift/references/creative-direction.md) |
| Plan twelve episodes, track likeness, and preserve approved pages | [Annual story template](.agents/skills/storybook-calendar-gift/references/story-year.md) |
| Configure inputs, check dates, export a PDF, and test stamp clearance | [Page and print checklist](.agents/skills/storybook-calendar-gift/references/month-and-print.md) |

The scripts generate a Monday-first Gregorian calendar and support one confirmed birthday with a stamp. Verify lunar festivals and other anniversaries for the target year and add them separately to the gift’s date layer. A browser can export the annual HTML as a digital PDF proof. Confirm trim size, bleed, binding holes, and physical stamp clearance before preparing a print edition.
