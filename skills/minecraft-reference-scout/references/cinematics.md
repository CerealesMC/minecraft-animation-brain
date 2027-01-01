# Directing a shot you can test

[Action and space](#action-and-space) · [Camera and cuts](#camera-and-cuts) · [Timing and acting](#timing-and-acting) · [Blocks and light](#blocks-and-light) · [Effects and sound](#effects-and-sound) · [Finding your style](#finding-your-style)

Pick the section that matches the problem. These exercises use the five in-house projects in [the atlas](../assets/atlas.json). They are starting points for original scenes. Each project needs its own answer.

## Action and space

**Write one sentence that can fail on screen.** For example, “The courier ducks under a beam, but the parcel catches.” If the courier clears the beam and the parcel never hits it, the gag vanishes. Decide what the audience needs to see before you animate the follow-through.

1. Block in three poses. The viewer needs to understand the route, the decisive change and its result. Sketch three thumbnails and cover the captions. Ask a viewer to name the change.
2. Place the character and one familiar block first. Mark the exit, the threat and the destination. Show how the character could move between them. Check the route at player height.
3. Choose one landmark that survives the cut. Test a doorway in one shot and its distinctive lintel in the next. If the audience has to remap the scene, widen the first shot or hold the exit a few frames.
4. Use layers with a job. A near post can reveal an entrance. The middle holds the gesture. A distant light can mark safety. Remove detail that competes with the hand, face or tool.

**Study** · [Roof gap](../assets/boards/roof-gap.jpg) keeps two ledges visible. Compare [Bow window](../assets/boards/bow-window.jpg), where the near shape can hide the distant actor. Try the same layout with a messenger and a moving gate.

**Trailer exercise** · At 30 fps, try a 150-frame miniature. Show the route on 1–45, interrupt it on 46–75, make the choice on 76–120 and leave the result on 121–150. These numbers just define the first test. Cut a shot if it adds no information. Try the same story in one moving shot and ask which version makes the choice clearer.

## Camera and cuts

Draw an arrow between the actors or along the route on a top-down sketch. Choose a side. Maintain screen direction until the viewer sees the turn, a neutral view or a deliberate crossing. The [Columbia Film Language Glossary](https://filmglossary.ccnmtl.columbia.edu/term/180-degree-rule/) explains this continuity convention and how filmmakers break it.

- **Size** — Start with a wide view when the question is “where?”. Come closer for “what changed?”. At the final display size, keep only the detail that helps answer that question.
- **Lens** — At the same camera position, try two focal lengths and crop the wider view to match. Next move the camera to keep the face equally large in both framings. Examine the new background scale and overlap. See [Blender camera settings](https://docs.blender.org/manual/en/latest/render/cameras.html?highlight=lens+type).
- **Follow** — Lock the camera at the first frame and play again. Mark the first instant the subject passes the safe edge. Start the move from a visible intention. Hold a near feature long enough for speed to register.
- **Cut on action** — Compare the last frame of A with the first three of B. Check the hand, prop side, movement direction and leading eye. Remove a repeated pose or add a bridging pose before touching blur.
- **Transitions** — A foreground wing can fill the frame. Try cutting on full coverage and again just before it. If the object returns from the wrong side, use a direct cut.

**Worked check** · In the Vanadia camera study, frame 206 defines a locked comparison. The arrow tip is outside in 11 of 15 samples from 206 through 220. In the moving camera it remains inside for all 15. The [three frames](../assets/boards/arrow-run.jpg) illustrate the shot. The counts come from a production check on 206–220. A point inside the frame can still be occluded. Play at normal speed to judge whether the target reads.

## Timing and acting

At a constant rate, the start of frame `f` is `(f − 1) / fps` seconds. Between 265 and 266 at 30 fps there is a 33.3 ms interval. For variable frame rate footage, use timestamps. A timestamp printed as 8.8 seconds does not identify a frame unless you know the time base.

1. **Draw the arc** of the active wrist or wing tip. Check spacing by marking it every other frame. A tight cluster slows the action. Wide spacing speeds it up. Review the [Graph Editor curves](https://docs.blender.org/manual/en/5.0/editors/graph_editor/fcurves/introduction.html) after the poses work.
2. **Lock contact** while the foot bears weight. For a tool, measure its motion relative to the wrist. Separately inspect the grip from the side. A perfectly constrained tool can still start in the wrong place.
3. **Try an eye lead.** For a notice, place the gaze change at the cue, let the head start three frames later and the shoulders six frames later. Compare with a simultaneous recoil. Adjust the gaps for distance, intention and frame rate.
4. **Give a crowd a cause.** Choose who can see the event, who sees a neighbour, and who only hears it. Try three starts at 21, 32 and 43, then move the obstacle. If the wrong witness still reacts first, change the cause. Equal delays are a teaching example.
5. **Loop through the seam.** For [the forge](../assets/boards/forge-loop.jpg), read 171, 180 and 4 as 171, 180 and 184 on an unwrapped chart. Watch the velocity through the join. Render a single cycle without repeating its first pose at the end.

**Experiment** · In [the offered hand](../assets/boards/offered-hand.jpg), separate the reach from the blade. Record two tests, wrist grip and weapon clearance. On the early version the blade met the head on frames 356–364. The correction took the weapon outside the reach. A start and end pose alone would have missed nine intervening frames.

### Moving attention through a shot

Use these boards for a three-pass exercise. The six *À la file* studies use 60 fps. The samples identify poses. Watch your own test in motion to judge timing.

1. **Follow the gaze.** Compare [535, 550 and 563](../assets/boards/soft-glance.jpg). Cover the mouth. Can you tell where the eyes move? Leave a brief hold on the first target after a blink. Turn the head a few frames after the eyes. Introduce the new subject on the expected side of the next cut.
2. **Keep the weight believable.** Follow the supporting shoe in [the walk](../assets/boards/sole-roll.jpg). Track the same point until its edge leaves the floor. On [the imitation](../assets/boards/duck-echo.jpg), mark when the body dips, the foot lifts and the wing opens. Give the student a recovery of its own.
3. **Hand the action to the group.** Pick out two separate responses in [the line](../assets/boards/passing-the-step.jpg). Keep the least confident follower in view as the camera moves [toward the finish](../assets/boards/last-in-line.jpg). Scrub the edges at each entrance, then switch to grayscale to check [the light on the face](../assets/boards/warm-turn.jpg).

If you have the motion templates, use `glance` to move the head keys relative to the eyes and `stride` to compare heel and toe contacts on the ground. Both exercises use their own geometry. Transfer the elapsed intervals to your rig and inspect the picture again.

## Blocks and light

Use a skin and a readable silhouette for the first test. Add geometry when it changes the profile, connection, motion or a meaningful close-up. Compare at final size. An extra bevel on every pixel can scatter the light and bury the face.

- Check a known-size block, a character and a door side by side. Preserve consistent pixel density across adjacent surfaces. Inspect UV seams, alpha edges and filtering at the closest and farthest distances. Keep the original files in a separate work area.
- Start with one motivated source. Decide which plane should stay dark. Put a midtone behind a bright silhouette or reverse the pair. Check in grayscale before changing saturation.
- Fix camera, pose, exposure and color transform. Render base, then add courtyard light, warmth and a local reflection. To isolate one contribution, compare consecutive images under the same view transform.
- For [light across the face](../assets/boards/light-crosses.jpg), the displayed patch medians for cheek and wall are 93 and 20 at 222, then 169 and 17 at 225. The differences are 73 and 152 on that render. These are image measurements from one shot. They provide no universal exposure target or physical illuminance.
- For an establishing scene, separate atmospheric depth from focus. Disable each in turn. Restore only what helps locate the route and subject.

## Effects and sound

Define which surface causes the event. Inspect the action before adding the light. Add the flash, fragments and trail independently, and inspect the first and last visible frame of each. A water wake should stay on the water after the wing leaves. A metal spark should depart from the point of contact.

[Blade contact](../assets/boards/blade-contact.jpg) shows gap, meeting and dispersal. In the companion exercise, the two surfaces first intersect on 265. The flash peaks on 266. Their separation is a creative test. Try a simultaneous peak and compare visibility of the edge.

For audio, mark visible foot contacts first. Add room, steps, impact and tail on separate tracks. Solo each onset, then check the entire mix. A peak is often later than the first audible sound. A noisy track can give a false detection. In the example the image begins at 8.800 s and the likely attack on the metal track is at 8.815 s. Listen at normal speed before moving it. A silent board supplies no evidence about the audio.

## Finding your style

Make a small choice that can survive a change of subject.

| If you prefer… | Try one change | Keep fixed | Sign of failure |
| --- | --- | --- | --- |
| A readable chase | Let the world slide past a steady subject | Flight path | No landmark suggests speed |
| A heavy strike | Hold at the top, tighten spacing near recovery | First contact | Hand slips off the handle |
| A quiet expression | Delay head and shoulders after the eyes | Eye target | Viewer misses the new intention |
| A restrained magical effect | Wait to peak the light until after touch | Source and contact | There is no cause for the glow |
| A spatial reveal | Let a near object clear the view | Destination | The audience loses direction |
| A playful pause | Hold success briefly before the second drop | Landing | The joke becomes a stall |

Run two versions with identical camera, rig, timing and sound except for the chosen variable. Show each once at delivery size. Ask a neutral question such as “Where did you look first?” Write down what the viewer saw. If you keep a choice, include the shot, reason and one exception. Revisit it on another project before calling it a signature.

For more vocabulary about mise-en-scène, editing and sound, see the [University of Vermont film terminology guide](https://site.uvm.edu/tutortips/film-television-studies-terminology/). For the recording workflow, see [research and local decisions](research.md).
