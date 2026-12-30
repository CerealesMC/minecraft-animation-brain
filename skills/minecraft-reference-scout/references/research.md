# From a search result to a useful decision

[Research](#find-a-source) · [Three frames](#a-personal-board) · [Mix](#combine-two-studies) · [Notebook](#local-decisions) · [Privacy](#before-sharing)

Commands run from the `minecraft-reference-scout` folder. Use `python3` if needed. All paths for your material should be **outside the checkout and the installed skill**. A folder under your home directory is convenient. These examples use `~/shot-lab`, which the notebook and export commands expand on Windows as well.

## Find a source

Start from an action. “Cinematic” could mean almost anything. “A rider vanishes behind a wall before the camera catches up” gives you a staging test.

| Need | Search for | Look for |
| --- | --- | --- |
| A complete Minecraft shot | Minecraft animation plus one verb and a place | An animator or studio page, credits and a finished sequence |
| Real-world motion | Water skimming, bird banking or hammer recoil | The support, direction and spacing before and after contact |
| Light or a location | Backlit gate at dusk, warm bounce on stone | An actual image with identifiable authorship and clear shadows |
| One filmmaker’s style | Their own channel and at least two credited works | A repeated choice in different contexts and a counterexample |

Use web search in the connected assistant when the brief asks for research. Prefer the creator's published page over reposts. Keep the source, credit, title, inspected range, evidence, a possible test and what you cannot verify. Separate the uploader, builder, animator and editor when the credits do. An attractive shot by one team does not establish how another team built its assets.

### Search options

```sh
python scripts/scout.py links "Minecraft animation river flight"
python scripts/scout.py web "minecraft animation" --provider peertube --limit 2
python scripts/scout.py web "castle sunset" --provider openverse --limit 2
python scripts/scout.py web "Minecraft animation flight" --provider youtube --limit 2
```

`links` works offline and only prints URLs. Clicking one opens a third-party search. `web` sends only the keywords and the provider's request options to a fixed search endpoint. Requests include ordinary HTTP metadata. Use generic words. The command never posts your notebook or filenames. Results are **unreviewed leads**. A response can be empty, rate limited or unavailable. No video or image is downloaded by these commands.

- [Sepia Search](https://sepiasearch.org/) indexes PeerTube videos. The [search documentation](https://docs.joinpeertube.org/use/search) describes local and global results.
- [Openverse](https://api.openverse.org/v1/) helps locate still-image source pages. Check authorship and reuse terms at the original page.
- [YouTube Data API](https://developers.google.com/youtube/data/reference/rest/v3/search/list) is optional. Set `YOUTUBE_API_KEY` locally for this provider. It goes in an HTTP request header. Never paste a key into a prompt, link, published file or command history. This provider uses the account's quota. Use `links` or an assistant's web search without an API key.

Only record a visual observation after inspecting the actual moment you cite. Make a separate audio note only if you heard it. If playback is inaccessible, keep the title and source as a lead. An access prompt, captions or a poster cannot support claims about motion. Never circumvent sign-in or age checks.

## A personal board

Use a local video you own or are permitted to use. Install FFmpeg for extraction. A closed collection can also stay text-only with links and timecodes. The instructions below assume a 30 fps example of at least 42 frames. Adjust the frame numbers and observation to match your own clip.

```sh
python scripts/build_board.py my-flight.mp4 --out ~/shot-lab/boards --id river-turn --title "River practice" --topic camera --tags "flight turn reflection" --frames 9 25 42 --labels Turn Touch Rise --look "The wing overlaps the horizon at the turn." --trial "Try a lower camera." --check "Can I see the wing leave the surface?"
python scripts/scout.py check --atlas ~/shot-lab/boards/atlas.json
python scripts/scout.py find "river turn" --atlas ~/shot-lab/boards/atlas.json
```

Add the next board with a fresh ID and `--append`. No source clip is copied. The helper writes one JPEG and a local JSON index. It preserves the sampled video timestamps. Use three distinct frames. For a custom timing board choose increasing timestamps. If you only have a link, do not invent frames. Use a notebook entry with attribution and a time range.

## Combine two studies

```sh
python scripts/scout.py mix wing-skim crystal-landing --fps 30 --start 1
python scripts/scout.py mix wing-skim crystal-landing --fps 60 --start 101 --stretch 1.25 --save ~/shot-lab/river.json
```

For the first command, use a low wing against water as a framing idea. The separate timing example has selected frames 163, 178 and 191. Subtract 163, then add the start frame. The result is **1, 16 and 29**. The new exercise tests the first water contact at 16 and a light peak 13 frames later. There is no measurement that the original peak occurs exactly at the final sample. You chose that timing for an experiment.

For other rates, convert elapsed seconds to output frames, apply the stretch and round the non-negative offset to the nearest integer with half steps up. Use `24000/1001` for a fractional rate. A saved JSON is a new file. Existing files are preserved.

## Local decisions

A reference, trial and decision have different jobs.

| Kind | What belongs here |
| --- | --- |
| `observation` | A visible or audible fact with a named source and a marker |
| `trial` | Your proposed change and a condition for judging it |
| `keep` | A choice that the creator explicitly accepted for this project |
| `avoid` | A choice that the creator explicitly rejected for this project |

```sh
python scripts/scout.py note "The tip is separate from the surface before the bank." --kind observation --source wing-skim --marker "frame 167" --topic camera --project River --book ~/shot-lab/choices.jsonl
python scripts/scout.py note "Hold the bank until the bridge clears the wing." --kind trial --topic camera --project River --book ~/shot-lab/choices.jsonl
python scripts/scout.py recall camera --project River --book ~/shot-lab/choices.jsonl
```

For an outside source, supply `--source` with its title, `--credit` with the actual credit, `--marker` with a time range and `--page` with its public HTTPS page. Tracking parameters and fragments are removed. Keep timecodes in `--marker`. Make sure the saved page still identifies the source. Never log private or expiring URLs.

After the creator actually chooses, a decision might read as follows.

```sh
python scripts/scout.py note "Keep the wide bank on this route. The doorway otherwise hides the low tip." --kind keep --confirmed --topic camera --project River --book ~/shot-lab/choices.jsonl
python scripts/scout.py recall --decisions --project River --book ~/shot-lab/choices.jsonl
```

To revise a choice, add a new entry and include `--replaces` with the earlier ID. Use `recall --history` to see superseded entries. The latest two matches are returned by default. The project name is case sensitive. The notebook contains plain text. It is private only while you keep the file private.

## Before sharing

1. Start a new folder and copy only what you intend to distribute. Exclude the original clips, scenes, maps, rigs, licensed assets, notes, private names and credentials.
2. Check every selected still, caption, embedded link, file path and credit. Three frames can still identify a private project. If rights are unclear, publish a text exercise using your own example instead.
3. Read the actual ZIP listing and open it elsewhere. Check the source history too. Ignoring a file cannot remove a copy already committed.
4. Keep a creator’s personal decisions separate. The included boards and direction prompts can be used without your notebook.

## Read a published still study

Keep personal projects and reference searches separate. The local command `python scripts/scout.py refs "boat" --studio KAZ` searches the bundled index without contacting a platform. A creator byline is distinct from a publishing channel. Follow the listed credit if attribution matters. Check playback and permissions on the original page before making a public claim.

| Identifier | What to open | Clock |
| --- | --- | --- |
| `ref-y6` or `Y6` | One three-cell board. When `strip` is present, match its rows to `beats` from top to bottom. | Seconds in the output, integer milliseconds in the index |
| `fng-l1` | Three finished stills, an earlier pass matching the middle still and optional controlled renders at the recorded tick | 24 fps, first tick 0 |
| `blade-contact` | An original three-cell board with project frame numbers | Original exercise offsets at 30 fps |

Use `python scripts/scout.py guide studio kaz` to see one approach to staging. The guide separates a visible observation from proposals for model detail, set, motion and review. Use `guide pair` to compare two directors or `guide practice 161` for controlled tests with an original character.

For a new shot, subtract the first source mark from every source mark. Multiply each offset by the output frame rate and stretch, divide by the source clock, round each result to the nearest whole frame with halves up, then add the one-based starting frame. This avoids accumulating error by rounding individual intervals. When two marks collapse onto one frame, increase the frame rate or stretch.

The full offline archive includes `studies.html`. Pin a timing board before choosing the framing board. Open the pair in the style lab and review the trial at playback speed. If the interval spans several edits, try a shorter stretch and explain the reason. Use the visible order of events without assuming an original camera path.

## Move between the browser and the terminal

In the extracted kit, open `index.html`. **Save trial** writes `shot-trial.json`. **Save notebook** writes `shot-notebook.json` with all projects currently in this tab. Move those exports into your own folder and keep them private. To use either file from this skill, run the following with the actual paths and the project name you entered.

```sh
python scripts/scout.py replay ~/shot-lab/shot-trial.json --lang fr
python scripts/scout.py recall --project River --book ~/shot-lab/shot-notebook.json --decisions
python scripts/scout.py mix wing-skim crystal-landing --fps 60 --stretch 1.25 --save ~/shot-lab/second-try.json
```

- `replay` uses the two board IDs, rate, start and stretch. It recalculates the timeline from the shared boards. It ignores any saved prompt text and never executes it.
- `recall` reads a browser notebook as a snapshot. The command-line notebook uses a separate JSONL history with sources, IDs and revisions. `note` appends only to that history.
- **Open JSON** in the lab loads a trial or merges notebook entries into this tab. Duplicate entries appear once. The lab accepts up to 300 notes per notebook. Loading a trial leaves existing notes alone.
- For an exercise saved by `mix`, the lab supports two distinct original or reference boards, a decimal stretch and a whole frame rate of 24, 25, 30, 48, 50, 60 or 120. A CLI-only plan using personal boards or a fractional frame rate stays usable as a plain JSON shot sheet. Share only what you mean to send.
