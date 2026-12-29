<h1 align="center"><a href="https://fournarin.github.io/claymation/"><img src="gallery/title.webp" width="640" alt="claymation"></a></h1>

<p align="center"><b>A clay kit for three.js and your coding agent.</b><br>Draw something and it comes alive. Describe a scene and it becomes a film.</p>

<p align="center"><a href="https://news.ycombinator.com/item?id=51090336"><picture><source media="(prefers-color-scheme: dark)" srcset="gallery/number-one-dark.webp"><img src="gallery/number-one-light.webp" width="440" alt="Number one on Hacker News, 28 December 2026"></picture></a><br>Shared by <a href="https://x.com/threejs/status/2137535652090810645">Three.js</a>, on the <a href="https://tympanus.net/codrops/discover/claymation/">Codrops</a> Discover page, and built by <a href="#come-and-help">30 people</a>.</p>

<p align="center"><a href="https://www.npmjs.com/package/claymation"><picture><source media="(prefers-color-scheme: dark)" srcset="https://fournarin.github.io/claymation/proof/npm-dark.svg"><img src="https://fournarin.github.io/claymation/proof/npm-light.svg" height="24" alt="On npm"></picture></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://github.com/fournarin/claymation/actions/workflows/test.yml?query=branch%3Amain"><picture><source media="(prefers-color-scheme: dark)" srcset="https://fournarin.github.io/claymation/proof/tests-dark.svg"><img src="https://fournarin.github.io/claymation/proof/tests-light.svg" height="24" alt="Tests on the main branch"></picture></a></p>

<p align="center"><a href="https://fournarin.github.io/claymation/"><img src="gallery/draw.webp" width="960" alt="A red clay cat stands on paper. A finger draws a blue circle beside it, which swells into clay and opens its eyes, then gets two legs and two arms pulled out of it. The pair turn up in a clay pond, on a floating island and beside HAPPY NEW YEAR in clay letters"></a></p>

<p align="center"><a href="https://fournarin.github.io/claymation/"><b>Draw your own in the browser</b></a><br>Nothing to install, nothing uploaded, and it works on a phone, so hand it to a child. Stick on clay eyes, a hat or a moustache, put your creature in a clay pond, on a floating island or beside your own words, and keep the film or send it as a link. Then <a href="https://github.com/fournarin/claymation/discussions/32">show us what came out</a>, the ugly ones too. With a class or children at home, there is a <a href="docs/classroom.md">one page activity</a>.</p>

## Look what people made

| | |
| --- | --- |
| <a href="https://x.com/dextune/status/2132249216969748982"><img src="https://pbs.twimg.com/amplify_video_thumb/2132033984507138048/img/07ze4ORrsMUcCVyj.jpg" width="420" alt="A clay island with palm trees, two people waving, longtail boats, a monkey, a food stall and a hot air balloon"></a><br><b>A day in clay Krabi</b> by [DEXTUNE](https://x.com/dextune) | <a href="https://mattcruikshank.github.io/pelican-bicycle/"><img src="https://raw.githubusercontent.com/MattCruikshank/pelican-bicycle/main/pelican-bicycle-web.webp" width="420" alt="A clay pelican in a blue scarf rides a red bicycle along a seaside boardwalk, two fish in the basket"></a><br><b>A pelican riding a bicycle</b> by [Matt Cruikshank](https://github.com/MattCruikshank) |
| <a href="https://slop-drift.vercel.app"><img src="https://raw.githubusercontent.com/Harshit17x/Slop-Drift/main/src/assets/maps/previews/clay.jpg" width="420" alt="A racing car on a clay road between apple trees, flower beds, a cottage and a bakery with a doughnut on its roof"></a><br><b>Doughnut Meadows</b> by [Harshit Bisht](https://github.com/Harshit17x) | <a href="https://github.com/kinchahoy/speaker-for-the-creds"><img src="site/made/media/castle.webp" width="420" alt="A clay castle room at night: a keeper in a purple hood points the way, a little white robot holds a blue key, and torches light up three small doors"></a><br><b>A castle behind the moon</b> by [Varun Rao](https://github.com/kinchahoy) |
| <a href="https://github.com/ammelto/clayhack"><img src="site/made/media/clayhack.webp" width="420" alt="ClayHack in fat clay letters on a stone floor. Below them stand a Valkyrie in a winged helmet, a kitten, a gnome in a red hat, a newt and two small monsters"></a><br><b>ClayHack</b> by [Alex Melton](https://github.com/ammelto) | <a href="https://github.com/cottongeeks/playground/tree/main/claymation-programmer"><img src="https://raw.githubusercontent.com/cottongeeks/playground/main/claymation-programmer/out/programmer.webp" width="420" alt="A clay programmer with a beard and round glasses types at night and clicks the desk lamp on"></a><br><b>A programmer, late at night</b> by [Deepak Jois](https://github.com/deepakjois) |

And two to watch: a runner, a sunny cemetery and two goofy zombies in [**Just out for a jog**](https://jhic.github.io/) by [jhic](https://github.com/jhic), and a tiny baker at work in [**A fox opens the bakery**](https://x.com/dextune/status/2131992519386808766) by [DEXTUNE](https://x.com/dextune).

[See them all](https://fournarin.github.io/claymation/made/) and press **👍 Like** under your favourites. The page puts the most liked first. [Send yours](https://github.com/fournarin/claymation/issues/new?template=made.yml).

Made something with claymation? We love showing it off, so it may turn up on Made by you with your name and a link back. Rather not? [Tell us](https://github.com/fournarin/claymation/issues/new) and we'll take it down.

## What it is

claymation is a clay kit for three.js, with a skill that teaches your coding agent to use it. Describe a scene, and the agent sculpts it, lights it, animates it twelve poses a second and renders the video. Every shape is made in code, with no downloaded models and no video AI.

Good for launch loops, page heroes, greetings, title letters and small games.

```bash
npx skills add fournarin/claymation
```

It works in Claude Code, Codex, Cursor and [many others](https://github.com/vercel-labs/skills). You need Node 22.20 or newer, and ffmpeg for video. Then ask for something:

> A clay cat asleep on a windowsill while rain runs down the glass, as a 6 second loop.

The agent looks at stills of its own work and fixes what's off. On an M1 Max each one takes about half a second. Installed the skill a while ago? `npx skills update` makes it that quick.

In our [test runs](evals/README.md) a scene took an agent 3 to 21 minutes. Those runs are all published, misses included.

## Four scenes that ship with it

| | |
| --- | --- |
| <img src="gallery/breakfast.webp" width="420" alt="A clay breakfast: fried egg on toast, strawberries, a steaming mug, jam and daisies"><br>*"A clay breakfast on a wooden table: fried egg on toast, strawberries, a mug of coffee with steam, jam and daisies."* | <img src="gallery/balloon-hill.webp" width="420" alt="A red and cream hot-air balloon beside a floating island with a cottage"><br>*"A hot-air balloon bobbing beside a little floating clay island with a cottage and a tree, birds and clouds drifting by. Loops."* |
| <img src="gallery/pad-hop.webp" width="420" alt="A clay frog hopping across drifting lily pads"><br>[Play it](https://fournarin.github.io/claymation/games/pad-hop/): *"A frog crosses an endless pond by hopping onto drifting lily pads."* | <img src="gallery/clay-letters.webp" width="420" alt="Clay letters spelling HELLO hop one after another beside a beating clay heart"><br>*"Rolled clay letters spelling HELLO hop one after another on a craft table, then the clay heart cut from a sheet beside them beats twice. Loops."* |

We polished these by hand over many rounds. The [films page](https://fournarin.github.io/claymation/showcase/) also has the ones made from a single sentence, labelled with how long each took.

## Without an agent

Edit a scene in the [playground](https://fournarin.github.io/claymation/playground/) and step through it frame by frame, or use the kit from npm:

```bash
npm install claymation three@0.162.0
```

<img src="gallery/bunny.webp" align="right" width="300" alt="A pink clay bunny with a red nose hops on the spot">

```js
// bunny.js
export const meta = { seconds: 2, light: 'studio', set: { backdrop: 0xf3c871 }, lens: { vignette: 0, blur: 0 } };

export function build({ kit, scene, camera, aspect }) {
  const { sd, op, piece, eye } = kit;
  kit.frame(camera, aspect, { target: [0, 0.82, 0], dir: [0.12, 0.3, 1], width: 2.3, height: 2.3 });

  // kit.sd has the shapes and kit.op joins them. A piece is a shape, the box it fits in (two corners) and a colour.
  const ear = (side) => sd.capsule([side * 0.15, 0.75, 0], [side * 0.22, 1.22, 0], 0.1, 0.075);
  const body = op.blend(0.08, sd.ellipsoid(0, 0.42, 0, 0.42, 0.42, 0.36), ear(-1), ear(1));
  const bunny = piece(body, [-0.6, -0.1, -0.5, 0.6, 1.4, 0.5], 0xf58aa5, { material: { hand: 1 } });
  scene.add(bunny);

  for (const side of [-1, 1]) {
    const e = eye(0.09); e.position.set(side * 0.13, 0.54, 0.33); e.rotation.x = -0.3; bunny.add(e);
  }
  const nose = piece(sd.sphere(0, 0, 0, 0.05), [-0.1, -0.1, -0.1, 0.1, 0.1, 0.1], 0xd8435f);
  nose.position.set(0, 0.42, 0.37); bunny.add(nose);

  // Called twelve times a second with the time in seconds.
  return {
    update(t) {
      const h = kit.hop(t, 1, 0.35);          // one hop a second, 0.35 high
      bunny.position.y = h.y; kit.squash(bunny, h.s);
      bunny.rotation.z = 0.08 * Math.sin(Math.PI * t);
    },
  };
}
```

```bash
npx claymation bunny.js --mp4      # or --webp, --gif, --still 0.5 --size 4k, --glb for Blender
```

The command line needs three.js 0.162. In a page of your own, newer releases work too.

From a clone of this repo, `--watch` draws the still again every time you save. It comes to npm with the next release.

```bash
npm run setup      # once
node skills/claymation/scripts/render.mjs bunny.js --still 0.5 --watch
```

npm 12 skips the install scripts of packages you haven't approved, so `gl` is left unbuilt and the render stops with "Could not locate the bindings file". Approve it once and build it:

```bash
npm install-scripts approve gl
npm rebuild gl
```

### On a web page

The same files play live. This puts the balloon island into a page ([see one](https://fournarin.github.io/claymation/pages/landing/)):

```html
<script type="importmap">{ "imports": {
  "three": "https://cdn.jsdelivr.net/npm/three@0.162.0/build/three.module.min.js",
  "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.162.0/examples/jsm/"
} }</script>
<canvas id="hero" style="display: block; background: #9fd3ea; width: 100%; aspect-ratio: 16 / 9"></canvas>
<script type="module">
  const kit = 'https://cdn.jsdelivr.net/npm/claymation@1.6.0/skills/claymation/assets/';
  const { mountStage } = await import(kit + 'stage/stage.js');
  await mountStage({ scene: kit + 'scenes/balloon-hill.js', canvas: document.querySelector('#hero'), clear: true });
</script>
```

It downloads about 240 KB, three.js included, and sculpts the island in the browser. `clear` leaves the paper out, so the island floats on any colour of yours. The canvas keeps its size, plays while it is on screen, and holds still for people who ask for less motion.

With a bundler, `npm install claymation three` and import it. In React:

```jsx
import { useEffect, useRef } from 'react';
import { mountStage } from 'claymation/mount';
import * as island from 'claymation/scenes/balloon-hill.js';

export function Clay({ scene = island }) {
  const box = useRef(null);
  useEffect(() => {
    const canvas = box.current.appendChild(document.createElement('canvas'));
    canvas.style.cssText = 'display: block; width: 100%; height: 100%';
    const stage = mountStage({ scene, canvas, clear: true });
    return () => { canvas.remove(); stage.then((s) => s.dispose()); };
  }, [scene]);
  return <div ref={box} style={{ aspectRatio: '16 / 9' }} />;
}
```

[Using the kit in your own code](docs/library.md) covers Vue and Svelte, clay letters and logos, drawings and stickers, and exporting.

## What makes it look like clay

<p align="center"><img src="gallery/breakdown.jpg" width="960" alt="One frog three times: plain smooth shapes, then with lumps and dents, then with the clay surface, light and lens"></p>

Smooth shapes come first. Then they are pressed: lumps, thumb dents, joins that melt together. Then come the waxy surface with its finger marks, a warm lamp over a paper backdrop, and a macro lens that makes it all look a hand's width tall. Poses change twelve times a second, and the surface shifts a little each time, as if somebody had touched it.

## Why not a video model?

| | claymation | AI video |
| --- | --- | --- |
| Change one thing | Edit a line. The rest stays put. | Prompt again. |
| Loop | The first and last pose are the same. | Often jumps. |
| On a web page | Runs live and reacts. | A video file. |

A video model is still the better choice for a crowd, a real face or a camera flying through a city. This is for small sets and a few characters, seen close.

## Limits

Your agent makes its films without a browser or a screen, and three.js 0.162 is the last release that can do that on any machine. In a page of your own, newer releases work too, up to 0.188 when we last looked. The clay is sculpted on the spot, so a detailed scene can take a few seconds before its first frame. Hands and human faces are hard to do well.

## Come and help

<!-- people -->
<p align="center">
<a href="https://github.com/fournarin" title="fournarin: Started it"><img src="gallery/people/fournarin.png" width="56" alt="fournarin: Started it"></a>
<a href="https://github.com/flaviomartil" title="flaviomartil: The sounds in Pad Hop, the rainy light, and creatures that nod"><img src="gallery/people/flaviomartil.png" width="56" alt="flaviomartil: The sounds in Pad Hop, the rainy light, and creatures that nod"></a>
<a href="https://github.com/Song-d-s" title="Song-d-s: Pad Hop tells you your best score right"><img src="gallery/people/Song-d-s.png" width="56" alt="Song-d-s: Pad Hop tells you your best score right"></a>
<a href="https://github.com/MalcolmChen97" title="MalcolmChen97: A wrong light says so instead of a black picture"><img src="gallery/people/MalcolmChen97.png" width="56" alt="MalcolmChen97: A wrong light says so instead of a black picture"></a>
<a href="https://github.com/yuvvalhushcoder" title="yuvvalhushcoder: The page you get for a wrong link"><img src="gallery/people/yuvvalhushcoder.png" width="56" alt="yuvvalhushcoder: The page you get for a wrong link"></a>
<a href="https://github.com/humoge7502" title="humoge7502: A missing scene file gets one clear line"><img src="gallery/people/humoge7502.png" width="56" alt="humoge7502: A missing scene file gets one clear line"></a>
<a href="https://github.com/jay23606" title="jay23606: Home and End keys in the playground"><img src="gallery/people/jay23606.png" width="56" alt="jay23606: Home and End keys in the playground"></a>
<a href="https://github.com/devkappiushon" title="devkappiushon: Wrote down everything a creature can do"><img src="gallery/people/devkappiushon.png" width="56" alt="devkappiushon: Wrote down everything a creature can do"></a>
<a href="https://github.com/AbdulJAbbarMahar" title="AbdulJAbbarMahar: How to put the island on a Vue page"><img src="gallery/people/AbdulJAbbarMahar.png" width="56" alt="AbdulJAbbarMahar: How to put the island on a Vue page"></a>
<a href="https://github.com/VSK-18" title="VSK-18: Mute stays muted, and a double click puts the playground divider back"><img src="gallery/people/VSK-18.png" width="56" alt="VSK-18: Mute stays muted, and a double click puts the playground divider back"></a>
<a href="https://github.com/hansliu-dev" title="hansliu-dev: One frame back or forward in the playground"><img src="gallery/people/hansliu-dev.png" width="56" alt="hansliu-dev: One frame back or forward in the playground"></a>
<a href="https://github.com/samccone" title="samccone: Clay is made many times faster"><img src="gallery/people/samccone.png" width="56" alt="samccone: Clay is made many times faster"></a>
<a href="https://github.com/webdevsamran" title="webdevsamran: Keys 1 to 8 pick the clay colour on the front page"><img src="gallery/people/webdevsamran.png" width="56" alt="webdevsamran: Keys 1 to 8 pick the clay colour on the front page"></a>
<a href="https://github.com/judelahage" title="judelahage: A clay film in one lesson, for a classroom"><img src="gallery/people/judelahage.png" width="56" alt="judelahage: A clay film in one lesson, for a classroom"></a>
<a href="https://github.com/MikeFTV" title="MikeFTV: Draw one for me knows a dinosaur"><img src="gallery/people/MikeFTV.png" width="56" alt="MikeFTV: Draw one for me knows a dinosaur"></a>
<a href="https://github.com/volkan-creator" title="volkan-creator: P pauses Pad Hop, creatures left alone yawn, a new-best chime, a head shake for no, and browser tests on Windows"><img src="gallery/people/volkan-creator.png" width="56" alt="volkan-creator: P pauses Pad Hop, creatures left alone yawn, a new-best chime, a head shake for no, and browser tests on Windows"></a>
<a href="https://github.com/sarthakshetty94" title="sarthakshetty94: A misspelt option gets the right one suggested"><img src="gallery/people/sarthakshetty94.png" width="56" alt="sarthakshetty94: A misspelt option gets the right one suggested"></a>
<a href="https://github.com/zeyadsleem" title="zeyadsleem: Esc closes the sticker box"><img src="gallery/people/zeyadsleem.png" width="56" alt="zeyadsleem: Esc closes the sticker box"></a>
<a href="https://github.com/CabbageCannon" title="CabbageCannon: Space plays the playground, comma and full stop step a frame"><img src="gallery/people/CabbageCannon.png" width="56" alt="CabbageCannon: Space plays the playground, comma and full stop step a frame"></a>
<a href="https://github.com/ruchipotamsetti" title="ruchipotamsetti: A candle light, low and warm with long shadows"><img src="gallery/people/ruchipotamsetti.png" width="56" alt="ruchipotamsetti: A candle light, low and warm with long shadows"></a>
<a href="https://github.com/arry043" title="arry043: A Clear button for the playground console"><img src="gallery/people/arry043.png" width="56" alt="arry043: A Clear button for the playground console"></a>
<a href="https://github.com/AyushX1602" title="AyushX1602: How to put the island on a Svelte page"><img src="gallery/people/AyushX1602.png" width="56" alt="AyushX1602: How to put the island on a Svelte page"></a>
<a href="https://github.com/wooruang" title="wooruang: A shared film says hello in Korean"><img src="gallery/people/wooruang.png" width="56" alt="wooruang: A shared film says hello in Korean"></a>
<a href="https://github.com/rohith200589" title="rohith200589: Clay letters can spell $ € £ ¥"><img src="gallery/people/rohith200589.png" width="56" alt="rohith200589: Clay letters can spell $ € £ ¥"></a>
<a href="https://github.com/rickyjohndeluna-sys" title="rickyjohndeluna-sys: The bouncing ball, the first scene to try in the playground"><img src="gallery/people/rickyjohndeluna-sys.png" width="56" alt="rickyjohndeluna-sys: The bouncing ball, the first scene to try in the playground"></a>
<a href="https://github.com/StarAtNyte" title="StarAtNyte: Make clay from a picture, by measuring it"><img src="gallery/people/StarAtNyte.png" width="56" alt="StarAtNyte: Make clay from a picture, by measuring it"></a>
<a href="https://github.com/73anthonyL" title="73anthonyL: The playground buttons name their keyboard shortcuts"><img src="gallery/people/73anthonyL.png" width="56" alt="73anthonyL: The playground buttons name their keyboard shortcuts"></a>
<a href="https://github.com/pkray2012" title="pkray2012: The command line answers --version and -h"><img src="gallery/people/pkray2012.png" width="56" alt="pkray2012: The command line answers --version and -h"></a>
<a href="https://github.com/lschiaffino" title="lschiaffino: A snow light, so white clay stays white"><img src="gallery/people/lschiaffino.png" width="56" alt="lschiaffino: A snow light, so white clay stays white"></a>
<a href="https://github.com/imanhaikal" title="imanhaikal: Pad Hop runs with storage blocked"><img src="gallery/people/imanhaikal.png" width="56" alt="imanhaikal: Pad Hop runs with storage blocked"></a>
<a href="https://github.com/fournarin/claymation/labels/good%20first%20issue" title="You? Pick something small"><img src="gallery/people/you.svg" width="56" alt="You? Pick something small"></a>
</p>

<p align="center"><img src="gallery/people/everyone.webp" width="830" alt="A group photo in clay: 29 creatures squeezed together on a green hill, hopping and laughing under confetti, each holding something from what they did, with a plain lump of clay among them"></p>

<details>
<summary><b>Who is who, and what they did</b></summary>

<img src="gallery/people/fournarin-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/fournarin"><b>fournarin</b></a>: Started it<br>
<img src="gallery/people/flaviomartil-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/flaviomartil"><b>flaviomartil</b></a>: The sounds in Pad Hop, the rainy light, and creatures that nod <a href="https://github.com/fournarin/claymation/pull/13">#13</a> <a href="https://github.com/fournarin/claymation/pull/14">#14</a> <a href="https://github.com/fournarin/claymation/pull/91">#91</a><br>
<img src="gallery/people/Song-d-s-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/Song-d-s"><b>Song-d-s</b></a>: Pad Hop tells you your best score right <a href="https://github.com/fournarin/claymation/pull/48">#48</a><br>
<img src="gallery/people/MalcolmChen97-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/MalcolmChen97"><b>MalcolmChen97</b></a>: A wrong light says so instead of a black picture <a href="https://github.com/fournarin/claymation/pull/57">#57</a><br>
<img src="gallery/people/yuvvalhushcoder-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/yuvvalhushcoder"><b>yuvvalhushcoder</b></a>: The page you get for a wrong link <a href="https://github.com/fournarin/claymation/pull/61">#61</a><br>
<img src="gallery/people/humoge7502-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/humoge7502"><b>humoge7502</b></a>: A missing scene file gets one clear line <a href="https://github.com/fournarin/claymation/pull/69">#69</a><br>
<img src="gallery/people/jay23606-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/jay23606"><b>jay23606</b></a>: Home and End keys in the playground <a href="https://github.com/fournarin/claymation/pull/71">#71</a><br>
<img src="gallery/people/devkappiushon-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/devkappiushon"><b>devkappiushon</b></a>: Wrote down everything a creature can do <a href="https://github.com/fournarin/claymation/pull/73">#73</a><br>
<img src="gallery/people/AbdulJAbbarMahar-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/AbdulJAbbarMahar"><b>AbdulJAbbarMahar</b></a>: How to put the island on a Vue page <a href="https://github.com/fournarin/claymation/pull/76">#76</a><br>
<img src="gallery/people/VSK-18-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/VSK-18"><b>VSK-18</b></a>: Mute stays muted, and a double click puts the playground divider back <a href="https://github.com/fournarin/claymation/pull/78">#78</a> <a href="https://github.com/fournarin/claymation/pull/83">#83</a><br>
<img src="gallery/people/hansliu-dev-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/hansliu-dev"><b>hansliu-dev</b></a>: One frame back or forward in the playground <a href="https://github.com/fournarin/claymation/pull/80">#80</a><br>
<img src="gallery/people/samccone-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/samccone"><b>samccone</b></a>: Clay is made many times faster <a href="https://github.com/fournarin/claymation/pull/84">#84</a><br>
<img src="gallery/people/webdevsamran-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/webdevsamran"><b>webdevsamran</b></a>: Keys 1 to 8 pick the clay colour on the front page <a href="https://github.com/fournarin/claymation/pull/92">#92</a><br>
<img src="gallery/people/judelahage-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/judelahage"><b>judelahage</b></a>: A clay film in one lesson, for a classroom <a href="https://github.com/fournarin/claymation/pull/95">#95</a><br>
<img src="gallery/people/MikeFTV-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/MikeFTV"><b>MikeFTV</b></a>: Draw one for me knows a dinosaur <a href="https://github.com/fournarin/claymation/pull/99">#99</a><br>
<img src="gallery/people/volkan-creator-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/volkan-creator"><b>volkan-creator</b></a>: P pauses Pad Hop, creatures left alone yawn, a new-best chime, a head shake for no, and browser tests on Windows <a href="https://github.com/fournarin/claymation/pull/113">#113</a> <a href="https://github.com/fournarin/claymation/pull/114">#114</a> <a href="https://github.com/fournarin/claymation/pull/154">#154</a> <a href="https://github.com/fournarin/claymation/pull/155">#155</a> <a href="https://github.com/fournarin/claymation/pull/160">#160</a> <a href="https://github.com/fournarin/claymation/pull/167">#167</a><br>
<img src="gallery/people/sarthakshetty94-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/sarthakshetty94"><b>sarthakshetty94</b></a>: A misspelt option gets the right one suggested <a href="https://github.com/fournarin/claymation/pull/116">#116</a><br>
<img src="gallery/people/zeyadsleem-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/zeyadsleem"><b>zeyadsleem</b></a>: Esc closes the sticker box <a href="https://github.com/fournarin/claymation/pull/117">#117</a><br>
<img src="gallery/people/CabbageCannon-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/CabbageCannon"><b>CabbageCannon</b></a>: Space plays the playground, comma and full stop step a frame <a href="https://github.com/fournarin/claymation/pull/119">#119</a><br>
<img src="gallery/people/ruchipotamsetti-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/ruchipotamsetti"><b>ruchipotamsetti</b></a>: A candle light, low and warm with long shadows <a href="https://github.com/fournarin/claymation/pull/121">#121</a><br>
<img src="gallery/people/arry043-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/arry043"><b>arry043</b></a>: A Clear button for the playground console <a href="https://github.com/fournarin/claymation/pull/127">#127</a><br>
<img src="gallery/people/AyushX1602-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/AyushX1602"><b>AyushX1602</b></a>: How to put the island on a Svelte page <a href="https://github.com/fournarin/claymation/pull/132">#132</a><br>
<img src="gallery/people/wooruang-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/wooruang"><b>wooruang</b></a>: A shared film says hello in Korean <a href="https://github.com/fournarin/claymation/pull/138">#138</a><br>
<img src="gallery/people/rohith200589-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/rohith200589"><b>rohith200589</b></a>: Clay letters can spell $ € £ ¥ <a href="https://github.com/fournarin/claymation/pull/139">#139</a><br>
<img src="gallery/people/rickyjohndeluna-sys-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/rickyjohndeluna-sys"><b>rickyjohndeluna-sys</b></a>: The bouncing ball, the first scene to try in the playground <a href="https://github.com/fournarin/claymation/pull/156">#156</a><br>
<img src="gallery/people/StarAtNyte-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/StarAtNyte"><b>StarAtNyte</b></a>: Make clay from a picture, by measuring it <a href="https://github.com/fournarin/claymation/pull/161">#161</a><br>
<img src="gallery/people/73anthonyL-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/73anthonyL"><b>73anthonyL</b></a>: The playground buttons name their keyboard shortcuts <a href="https://github.com/fournarin/claymation/pull/162">#162</a><br>
<img src="gallery/people/pkray2012-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/pkray2012"><b>pkray2012</b></a>: The command line answers --version and -h <a href="https://github.com/fournarin/claymation/pull/164">#164</a><br>
<img src="gallery/people/lschiaffino-clay.png" width="44" align="absmiddle" alt=""> <a href="https://github.com/lschiaffino"><b>lschiaffino</b></a>: A snow light, so white clay stays white <a href="https://github.com/fournarin/claymation/pull/170">#170</a><br>
<a href="https://github.com/imanhaikal"><b>imanhaikal</b></a>: Pad Hop runs with storage blocked <a href="https://github.com/fournarin/claymation/pull/65">#65</a>

</details>
<!-- /people -->

**Got an idea, or something you'd love to make? Go for it.** A scene, a game, a new trick for the kit, something we'd never think of. It doesn't have to be on a list and you don't have to ask first, just send a pull request.

Once it's merged you're in the photo too, as a clay creature with something from what you did. The grey lump is keeping your place. No idea yet? [Pick something small](https://github.com/fournarin/claymation/labels/good%20first%20issue).

Some of it needs no setup at all, like [a translation](CONTRIBUTING.md#something-small). The rest is in [CONTRIBUTING.md](CONTRIBUTING.md). Not sure about something, or want to talk an idea over? [Ask here](https://github.com/fournarin/claymation/discussions).

Every change is in the [changelog](CHANGELOG.md), and finished versions are under [releases](https://github.com/fournarin/claymation/releases). [MIT licence](LICENSE).
