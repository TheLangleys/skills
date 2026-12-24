---
name: sculta
description: >
  Use when you need a 3D model: a part to 3D-print, a mesh or asset for the web or a game engine, or a rendered view or dimensioned drawing of an object for a diagram or document. Covers the `sculta` CLI and its Sculta-Pipe language, the unit and format for each use, checking the geometry and every output, and what the installed build cannot do. Not for showing, animating or lighting a model on a web page (`web-craft`) or deciding what visuals a report needs (`reporting`).
---

# Sculta

`sculta` builds solid 3D models from a short script in its Sculta-Pipe language, checks that every part is watertight, and exports meshes, PNG previews and SVG drawings. The workspace installs the npm build (`sculta --version` ends in `(WASM)`) as a command-line tool, not as an MCP server: a CLI costs context only in the sessions that use it.

## Learn the language from the tool

Run `sculta spec` before you write a script: it is the language reference for the installed version. `sculta spec --topic <deform|curves|uv|remesh|scene>` adds the advanced operations, and `sculta --help` lists the commands and options.

The package's own skill, `$(npm root -g)/sculta-3d/SKILL.md`, has worked recipes (meshing gears, a hollow enclosure, a threaded bolt). Its advice to prefer the MCP server does not apply here.

## Model

1. Write the script to a `.sculta` file in a scratch directory created with `ledger scratch`, which records the directory in your [ledger](../ledger/SKILL.md). The script is the model's source: deliver it with the mesh, and commit it beside the mesh when the mesh goes into a repository.
2. Set the unit on the script's first line: `units("mm")` for anything printed or measured, and the default, metres, for web and game assets.
3. Write the whole part or assembly in one script and evaluate it in one call:

   ```sh
   sculta eval --strict --critique --scene --render preview.png part.sculta
   ```

4. The model is ready when:
   - every part reports `WT=ok NM=0`, and its `size=` matches the dimensions asked for;
   - every `lint[...]` line is fixed, or describes something you meant, such as a part that should touch another;
   - you have opened `preview.png` and it shows the object asked for.

Keep `--strict`, the default. A failed evaluation exits nonzero and rolls the part back; fix the script. Do not pass `--no-strict` to get a mesh out, even when the preview looks right or the asset is only for the web: the preview cannot show a hole in a surface, slicers refuse or misprint an open mesh, and web renderers show it as a seam.

What the language reference leaves out:

- **Pass `--scene` for a model with more than one part.** Without it, only the last part changed is exported or rendered.
- **Make a cutter pass through the faces it cuts.** A cutter that ends flush with a face leaves a zero-thickness skin or an empty result.
- **Overlap parts you join with `add` slightly.** Parts that only touch at a face do not join.
- **Name helper shapes with a leading `_`** (`_hole`), so they stay out of the exported scene.
- **Bevel before `shell`,** so the inner and outer walls stay even.

## Output for each use

| Use | Unit | Output | Notes |
|---|---|---|---|
| 3D printing | `units("mm")` | `--out part.3mf` | `.3mf` records the unit. Use `.stl` only for a tool that needs it: it is written in the model's unit, which slicers read as millimetres. Give round features that must fit `segs=64`, and model fitted holes before cosmetic bevels. |
| CAD exchange | `units("mm")` | `--out part.step` | |
| Web or game asset | metres | `--out model.glb` | glTF 2.0 with PBR materials, always in metres whatever the script's unit. `mat()` colours are sRGB. |
| Picture of the object | any | `--render view.png --view iso` | `--view` also takes `quad` (four views, the default), `front`, `back`, `left`, `right` and `top`; `--size` sets the pixels. |
| Dimensioned drawing | `units("mm")` | `--draw drawing.svg` | Check it before use, as below. |

Open every image and drawing before you deliver it, and check that it shows what you modelled. The drawing is the least reliable output: in 0.4.6 it drew a cylinder standing on a plate as a stray line floating above the plate in the front and side views. View an SVG by opening it in `agent-browser` and taking a screenshot; ImageMagick fails on its fonts. When a drawing is wrong, deliver the rendered views with the dimensions from the `eval` output instead, and say why.

## What the installed build cannot do

The upstream documentation describes the native build. The npm build installed here lacks:

- **`sculta inspect`** for mesh facts and wall thickness. Use `sculta eval --critique` on the script.
- **Importing a mesh file.** `load("part.stl")` fails with "filesystem import disabled in sandboxed mode", so an existing mesh cannot be changed or measured.
- **`.blend` export,** which needs Blender. The workspace does not install it.

When a task needs one of these, report the gap to the operator instead of working around it.
