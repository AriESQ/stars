# Quake3VJ · Blender 32

The original 32 characters are ready to import into Blender. Each `.glb` at the top of the repository contains the mesh, materials, textures, and animation clips for one character. Download a single file to use a character. Clone the repository if you want to change how the characters are built.

## Open a character in Blender

1. Open [moss.glb](moss.glb) on GitHub and choose **Download raw file**. The same steps work for any of the 32 GLBs.
2. In Blender, set **Output Properties → Frame Rate** to **60 fps** before importing. This makes the timeline line up with the baked samples.
3. Choose **File → Import → glTF 2.0 (.glb, .gltf)** and select the downloaded file.
4. Switch to **Material Preview**. In the **Dope Sheet**, switch to **Action Editor** to inspect the imported clips. For characters with several animated parts, use the **NLA Editor** to inspect their tracks together.
5. Set the playback range to the action you want. A 16-second loop at 60 fps has 960 unique frames. If the last key repeats the first pose, end playback one frame before that closing key.

The models have different clip lengths. Moss includes *Roam*, *Call*, and *Hop*. Some use animated object transforms as well as armatures. Keep the imported hierarchy intact. The procedural controls live in the Python source. Use your own lighting and camera in Blender.

See the [Blender glTF manual](https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html) for importer settings and material support.

## Build from source

The generators run in a normal Python environment. Blender is only needed for viewing or further editing. The tested setup used Python 3.12.10, NumPy 2.4.4, and Pillow 11.3.0.

```sh
git clone https://github.com/Trashsurgery/Quake3VJ-Blender-32.git
cd Quake3VJ-Blender-32
```

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe build.py --list
.\.venv\Scripts\python.exe build.py moss
```

### macOS and Linux

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python build.py --list
.venv/bin/python build.py moss
```

The result is `build/moss.glb`. Each run replaces only that generated copy. The 32 published files in the repository root stay intact. Use `build.py --all` to run each generator in its own Python process. The desktop tools, rendering pipeline, videos, and game packages are outside this project.

## Write a compatible script

Start with a working example that changes just one property. Make the directory `characters/moss_red/` and save the following as `characters/moss_red/recipe.py`.

```python
from pathlib import Path
import sys

def generate():
    # Load one complete character family in this process.
    moss = Path(__file__).resolve().parents[1] / "moss"
    sys.path.insert(0, str(moss))
    import editable, materials, motion, sculpt

    mesh = sculpt.model(0)
    frames, clips, _ = motion.score()
    maps = materials.atlas("red")
    glb = editable.glb(mesh, frames, clips, maps)
    return glb, []
```

Run `python build.py moss_red` with your virtual environment's Python. Import `build/moss_red.glb` in Blender. You should see red skin, the same webbed feet, and all 16 Moss actions. Change `"red"` to `"default"` to compare. Each recipe runs in a fresh process because character folders use local module names such as `geometry` and `motion`.

### Extend the example

To own the full design, copy the [Moss source folder](characters/moss) to a new lowercase directory under `characters/`. Keep its local modules together. The build command discovers directories containing `recipe.py` or `editable.py`. Use the copied recipe's local imports, then change one layer at a time.

| File | What to change |
| --- | --- |
| [geometry.py](characters/moss/geometry.py) | Mesh primitives, face winding, normals, and UV rectangles |
| [sculpt.py](characters/moss/sculpt.py) and [face.py](characters/moss/face.py) | Body proportions, limb silhouettes, eye shape, and which bones carry each surface |
| [materials.py](characters/moss/materials.py) | Colors, patterns, texture atlas, and emission |
| [rig.py](characters/moss/rig.py) and [motion.py](characters/moss/motion.py) | Joint placement, limb constraints, poses, and timing |
| [editable.py](characters/moss/editable.py) | glTF nodes, skin weights, clips, texture embedding, and binary export |
| [recipe.py](characters/moss/recipe.py) | The order of the steps and any final processing |
| [build.py](build.py) and [gltf60.py](gltf60.py) | Shared command line and 60 fps resampling |

For example, change one toe reach in `foot()` in the copied `sculpt.py`. Preview both the standing pose and *Hop* before changing its joint positions. When editing limbs, update their contact points and motion targets together. For a different rig, see [Eyebright's flexible stem](characters/eyebright/sculpt.py) or [Resonator's rigid parts](characters/resonator/recipe.py).

### The recipe interface

A custom `recipe.py` defines a zero-argument `generate()` function. It returns a pair `(raw, panels)`.

- `raw` is a complete glTF 2.0 binary as Python `bytes`. Include at least one mesh and one animation. Embed image data and the binary buffer so the file works by itself.
- `panels` is normally `[]`. The optional list of PNG byte strings is for the built-in CRT exporter with 16 initial display nodes. For an ordinary screen or an animation already baked into your GLB, leave this list empty.
- The shared sampler expects tightly packed float32 animation accessors, strictly increasing times in seconds, and translation, rotation, or scale channels. Use `LINEAR` or `STEP` interpolation. Use unit quaternions in glTF order `[x, y, z, w]`. Keep adjacent quaternion signs consistent.
- For an independently authored, already sampled GLB, set the document's `extras.sampleRate` to `60` and return an empty panel list. The builder then preserves the supplied bytes. Only use this shortcut when the file actually has that timing.
- An optional `finish.py` can define `polish(animation)` and return complete GLB bytes after resampling. [Treadpole](characters/treadpole/finish.py) uses this to maintain the path of the moving treads.

In the Moss source, +X points forward, +Y points to the viewer's right in a front view, and +Z points up. Its exporter handles conversion to glTF space. Keep the existing root transform when extending that rig. Match the order of joint indices to the skin's joint list. Use up to four influences per vertex with nonnegative weights adding to one.

### Verify your changes

- Build from a fresh process. Import the result from `build/` into an empty Blender scene, then check its front, side, and rear.
- Test a full movement and the transition from the last frame back to the first. Look for sliding contacts, detached surfaces, or a doubled closing pose.
- Check moving screens at normal size and close up. The scanlines should stay fixed on the glass as text and traces change behind them. [Cathode](characters/cathode/crt.py) shows how that is done.
- Move just the GLB to a different folder and import it again to confirm that it has no external texture dependencies.

For an unchanged build, compare `moss.glb` and `build/moss.glb` with `Get-FileHash` in PowerShell or `shasum -a 256` on macOS. The published 32 and their rebuilds matched byte for byte in the tested Windows environment. Other platforms or library versions can produce different bytes, particularly for texture encoding and floating-point calculations.
