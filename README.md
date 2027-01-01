# ![Minecraft Animation Brain](art/wordmark.svg)

<p align="center">
  <strong>Pick a frame. Borrow a rhythm. Test the idea in your own shot.</strong><br>
  An offline style lab and the <code>minecraft-reference-scout</code> skill for Codex and Claude Code.
</p>

<p align="center">
  <a href="https://github.com/CerealesMC/minecraft-animation-brain/archive/refs/heads/main.zip"><strong>Download the lab</strong></a> &nbsp;·&nbsp;
  <a href="studies/README.md">Reference room</a> &nbsp;·&nbsp;
  <a href="#first-exercise">First exercise</a> &nbsp;·&nbsp;
  <a href="gallery/README.md">28 boards</a> &nbsp;·&nbsp;
  <a href="#install">Install</a> &nbsp;·&nbsp;
  <a href="#research">Research</a> &nbsp;·&nbsp;
  <a href="#your-notebook">Notebook</a> &nbsp;·&nbsp;
  <a href="#directing-guide">Directing guide</a>
</p>

![Four studies of a hammer strike, low flight, a turn and a parry.](art/workshop.jpg)

The **brain** is a collection of annotated shot boards, a search tool and a notebook you control. Give it an action such as “skim the water”. It finds a framing example, suggests a timing study and gives you three frames to try. Review your own shot and save the choice that worked. A later session can look up that decision by project.

This is the reference companion to [Minecraft Animation Skills](https://github.com/CerealesMC/minecraft-animation-skills). That kit has 15 skills, Blender exercises and After Effects tools. **Reference Scout** is a separate skill in this repository. Both kits share 28 original boards and shot IDs. Named reference studies live in this private collection.

## Reference room

[**Browse the 617 sources on GitHub →**](studies/README.md) · [FNG / Atmos](studies/fng.md) · [40 styles](studies/studios.md) · [46 comparisons](studies/pairs.md) · [Model and light tests](studies/practice.md)

| First pass | Finished edit |
| --- | --- |
| ![Glove and cheek before compositing](skills/minecraft-reference-scout/assets/studies/fng/F3-0899-first.jpg) | ![Glove and cheek in the finished film](skills/minecraft-reference-scout/assets/studies/fng/F3-0899-edit.jpg) |

**FNG / Atmos · [AkumaMC Summer](https://www.youtube.com/watch?v=moitbccTMok&t=37s) · 00:37.458.** Trace the edge of the glove. Which surfaces receive the cyan light before the wider glow appears?

Open `studies.html` after extracting the full ZIP. Move the divider, switch to **± Character lights**, then try **Three moments**. The A/B tests use separate controlled renders. The film stills, first passes and proposed exercises have distinct labels.

1. Search by artist, action or ID. Try **FNG**, **Y6** for KAZ’s boat or **R1** for RedOpera’s crowd.
2. Click **Pin timing** on a board. Choose a different board for framing and click **Mix these boards**. Set your own frame rate and starting frame.
3. Test the three markers with your own rig. The 44 [breakdowns](studies/timing.md) help check the order of a gesture. Survey stills can span cuts. Check playback before adopting any timing.

The browser interface and all 22 FNG close studies work in English and French. The larger [publisher index](studies/README.md#by-publisher) and [subject notes](studies/subjects.md) keep their French field observations. Creator links open only on request. These reference images are for private study. Review redistribution permissions before making the collection public.

## First exercise

1. **[Download the full ZIP](https://github.com/CerealesMC/minecraft-animation-brain/archive/refs/heads/main.zip)** and extract the folder. Open `index.html` locally in a modern browser. The lab works offline. Choose **FR** for French. On GitHub, read the [illustrated gallery](gallery/README.md) without installing anything.
2. **Search for `low flight` or `vol au ras de l’eau`.** The default pair uses a wing under a bridge and a glowing crystal. Click a board and step through its three pictures using the left and right arrows.
3. **Try a cut.** Leave the rate at 30 fps, the start at 1 and stretch at 1. The lab puts the approach on **1**, contact on **16** and a light peak on **29**. Choose **Copy prompt** to take the exercise into your assistant.
4. **Compare two versions.** In A, let the water brighten on contact. In B, delay the brightest point by 13 frames. Keep the first ripple on contact in both. Watch once at normal speed. Can you tell what touched the surface before the light draws your eye?

**Framing from [Le raccourci](gallery/README.md#le-raccourci)** · The low wing traces a clear strip of water under the bridge.

![Bank at 167, skim at 182 and rise at 191.](skills/minecraft-reference-scout/assets/boards/wing-skim.jpg)

**Timing from [FairyNetwork](gallery/README.md#fairynetwork)** · The feet meet the crystal on 178. An upper facet is brighter on 191.

![Descent at 163, landing at 178 and light at 191.](skills/minecraft-reference-scout/assets/boards/crystal-landing.jpg)

The experiment translates the gaps of **15** and **13** source frames to a new scene. The brightest moment in your test is an artistic choice. Three stills cannot reveal an entire animation curve. Frame 1 begins at zero seconds. At 60 fps the same intervals give **1, 31, 57**.

<details>
<summary><strong>More actions to try</strong></summary>

| Goal | Open a board | Change one thing |
| --- | --- | --- |
| Keep the hand on a tool | [La fugueuse · raised hammer](skills/minecraft-reference-scout/assets/boards/raised-hammer.jpg) | Keep a short length of handle visible below the grip as the arm lifts. |
| Keep the target readable | [Vanadia · arrow run](skills/minecraft-reference-scout/assets/boards/arrow-run.jpg) | Compare a locked camera with a delayed follow over the same 15 frames. |
| Make a small expression read | [FairyNetwork · blink](skills/minecraft-reference-scout/assets/boards/soften-the-face.jpg) | Start the eye movement before the head turns. Test at delivery size. |
| Explain a jump | [Le raccourci · roof gap](skills/minecraft-reference-scout/assets/boards/roof-gap.jpg) | Hold both ledges in frame through the takeoff. |

</details>

## Read a turn at two frame rates

![The eyes shift first in À la file](skills/minecraft-reference-scout/assets/boards/soft-glance.jpg)

*À la file* uses [Rio’s Simplified MC Rig](https://riostarlin.gumroad.com/l/twbjuh) by Rio Starlin ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). We adapted the Maya model and eye sprites for Blender and rebuilt the controls.

**What you can see.** At 535 the character is watching a nearby bird. At 550 the gaze has shifted. At 563 the head follows. Look at the corner of the mouth as well as the pupils. The [group](skills/minecraft-reference-scout/assets/boards/passing-the-step.jpg) answers in stages.

**What to try.** Use this framing and borrow the spacing from [a planted step](skills/minecraft-reference-scout/assets/boards/sole-roll.jpg). Run these commands in the repository root.

```sh
python skills/minecraft-reference-scout/scripts/scout.py find "caneton imitation"
python skills/minecraft-reference-scout/scripts/scout.py mix soft-glance sole-roll --fps 30 --start 1
```

The walk samples are **21, 32, 44 at 60 fps**. The lab subtracts the first sample, converts the elapsed time and rounds on the target grid. The test lands on **1, 7, 13 at 30 fps**. Pin timing in the offline reader to try it with your own shot. Watch the test in motion before saving a decision.

## Install

The browser lab needs no Python, login or running server. For the skill or terminal tools, use Python 3.10 or later. Run these commands beside `install.py` after extracting the full kit. Use `python3` if that is the name on your system.

```sh
python install.py --target both --dry-run
python install.py --target both
```

| Client | Install just for this client | Start a request |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `python install.py --target codex` | `$minecraft-reference-scout Find a clean way to stage a low flight.` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `python install.py --target claude` | `/minecraft-reference-scout Find a clean way to stage a low flight.` |

The installer checks the [file list](skill-files.json). It skips existing folders in `~/.agents/skills` and `~/.claude/skills`. Use `--project "/path/to/an-existing-project"` to install in that project. Back up your own edits before moving a previous version out of the search path. Start a fresh session to discover newly installed skills.

For clients that accept individual skills, run `python install.py --zip-dir uploads`. The standalone ZIP contains the skill, its scripts, notes and boards. The [full ZIP](https://github.com/CerealesMC/minecraft-animation-brain/archive/refs/heads/main.zip) also includes the interactive lab.

## Research

Ask for an action, the place where it happens and a visible problem. Here is a complete request for Codex. Replace the leading `$` with `/` in Claude Code.

```text
$minecraft-reference-scout I am staging a turn under a low bridge.
The wing disappears into the wall. Find one useful framing example
and one contrasting timing study. Show what you actually saw.
Make a three-beat test at 30 fps. Tell me what to watch in playback.
Keep the exercise local and use original designs.
```

### Ask for a credited example

From the installed skill folder, try the following commands. The default search returns two examples. `--studio` filters credited names. `--3d` keeps entries visually classified as 3D.

```sh
python scripts/scout.py refs "FNG rune light"
python scripts/scout.py refs "boat" --studio KAZ --limit 1
python scripts/scout.py show fng-a3 --lang fr
python scripts/scout.py guide subject pnj --limit 1
python scripts/scout.py mix blade-contact fng-a3 --fps 30 --start 152
python scripts/scout.py check --references
```

**Worked test.** A strike in `fng-a3` has selected marks at 1154, 1157 and 1164 on a 24 fps source. The intervals are 3 and 7 ticks. Retiming the offsets from the first mark yields **152, 156 and 165** at 30 fps. Try that spacing with the framing of `blade-contact`. These are proposed keys for a new shot. They do not describe the keyframes of either project. Check the hand and elbow with [Pose Check](https://github.com/CerealesMC/minecraft-animation-skills#check-a-wrist) before adding sparks.

### Stay offline or look outside the collection

| Mode | What happens |
| --- | --- |
| **Refs** | Search 617 publications and 22 close studies by publisher, visible action or ID. **Guide** connects studies to model tests and decisions about staging. |
| **Find** | A bilingual keyword index returns up to two matches by default. **Show** opens one study. **Mix** uses the first board for framing and the spacing of the second for timing. |
| **Prepare links** | The browser and `links` prepare search links locally. Opening a link sends the search terms to that service. |
| **Discover** | Ask a web-enabled assistant to search a specific action. The optional `web` command queries PeerTube through Sepia Search, Openverse for stills, or YouTube with your own `YOUTUBE_API_KEY` environment variable. |
| **Verify** | Keep the original page, credits and inspected range. Mark leads unreviewed until you can see the relevant passage. A title alone is insufficient to describe a camera move. |
| **Add a personal board** | Use FFmpeg and a local clip you can use. Select three frames, add an observation and a review question. Your personal atlas lives outside this repository. |

Use generic public keywords. A search provider receives the terms and ordinary request metadata. Online discovery returns source-page leads. There is no automatic download of source footage or upload of your notes. See the [research guide and source documentation](skills/minecraft-reference-scout/references/research.md).

<details>
<summary><strong>Run the tools directly</strong></summary>

Run these examples in sequence from the extracted kit. The first command changes to the skill directory.

```sh
cd skills/minecraft-reference-scout
python scripts/scout.py check
python scripts/scout.py find "vol au ras de l’eau" --limit 1 --lang fr
python scripts/scout.py show wing-skim
python scripts/scout.py mix wing-skim crystal-landing --fps 30 --start 1
python scripts/scout.py mix wing-skim crystal-landing --fps 60 --save ~/shot-lab/flight.json
python scripts/scout.py links "animation low flight over water"
```

To request new public leads, choose a provider. Availability depends on that service.

```sh
python scripts/scout.py web "minecraft animation" --provider peertube --limit 2
python scripts/scout.py web "water reflections" --provider openverse --limit 2
```

For your first private study, replace `my-flight.mp4` and the frame numbers with your own. Use `--append` and a new ID to add another board to an existing personal atlas. The browser lab uses the fixed shared selection. Use `--atlas` in the terminal for your own boards.

```sh
python scripts/build_board.py my-flight.mp4 --frames 9 24 37 --out ~/shot-lab/boards --id river-turn --title "River turn" --tags "water bank"
python scripts/scout.py find "river turn" --atlas ~/shot-lab/boards/atlas.json
python scripts/scout.py mix river-turn crystal-landing --atlas ~/shot-lab/boards/atlas.json
```

</details>

## Your notebook

**In the lab**, enter a project name and record a trial, a choice to keep or one to avoid. Name a visible reason. Use **Save notebook** before closing or reloading the tab. **Open JSON** restores notes or a saved trial. Your files remain on your device until you choose to share them.

**In the terminal**, use the same project name. The reader can recover a browser trial or look up a project's decisions in a saved notebook. These commands run from the skill directory and assume you moved the exports to `~/shot-lab`.

```sh
python scripts/scout.py replay ~/shot-lab/shot-trial.json
python scripts/scout.py recall --project River --book ~/shot-lab/shot-notebook.json --decisions
```

For ongoing production use the [JSONL notebook](skills/minecraft-reference-scout/references/research.md#local-decisions) with source credits, markers and revision IDs. `note` adds entries. `recall` selects the current project. A revision can replace a previous choice without erasing it.

The notebook gives a future session a record it can consult. It does not train a model. Keep the notebooks, source movies, maps and original production files in your own workspace. Only selected stills and direction notes are distributed here.

## Directing guide

Read one section while working on a shot. Each check has a purpose and a way to try it.

| I want to… | Start here |
| --- | --- |
| Make a silent action legible | [Action and space](skills/minecraft-reference-scout/references/cinematics.md#action-and-space) |
| Follow a fast subject without losing the target | [Camera and cuts](skills/minecraft-reference-scout/references/cinematics.md#camera-and-cuts) |
| Give a pose weight or stagger a group | [Timing and acting](skills/minecraft-reference-scout/references/cinematics.md#timing-and-acting) |
| Keep a blocky silhouette clear | [Blocks and light](skills/minecraft-reference-scout/references/cinematics.md#blocks-and-light) |
| Test contact, flash and sound separately | [Effects and sound](skills/minecraft-reference-scout/references/cinematics.md#effects-and-sound) |
| Decide which choices belong in the next shot | [Finding your style](skills/minecraft-reference-scout/references/cinematics.md#finding-your-style) |

For a hands-on follow-up, open the [six motion studies](https://github.com/CerealesMC/minecraft-animation-skills/tree/main/examples/motion-studies) and edit a pose or a timing curve. Try `glance` for the eye lead and `stride` for the change of support. To review the assistant instructions, open [SKILL.md](skills/minecraft-reference-scout/SKILL.md).

<details>
<summary><strong>Check a local copy</strong></summary>

Run `python -m unittest discover -s tests -v` in the root. The tests use temporary folders and offline fixtures. The personal-clip test uses FFmpeg with a generated pattern. A release includes `SHA256SUMS.txt` for its two ZIPs.

</details>

Original exercises, annotations and tools by [CerealesMC](https://github.com/CerealesMC). Credit the creators of any references you add and check the rights for the way you plan to use them. Independent project. Unaffiliated with Mojang or Microsoft.

If the lab helped you fix a shot, leave a star on [GitHub](https://github.com/CerealesMC/minecraft-animation-brain). ★
