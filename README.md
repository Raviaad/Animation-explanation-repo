# Educational Animation

## Original toolkit: timeline validation

This early-stage project adds a renderer-independent scene timing validator to a curated collection of upstream tools. Python 3.11 is recommended; no additional dependencies or submodules are required for the validator.

```sh
python animation_timeline.py examples/water-cycle.json
python -m unittest discover -s tests -v
```

The JSON example describes a ten-second water-cycle lesson. Validation checks contiguous integer-millisecond shot boundaries and required actions; it does not render video. See [architecture](docs/architecture.md), [roadmap](docs/roadmap.md), [impact](docs/impact.md), and [contributing](CONTRIBUTING.md). Upstream projects retain their own licenses and are not authored by this repository's maintainer.


A collection of 20 upstream projects for building animated educational and explanatory videos.

Each project is a Git submodule pinned to a specific upstream revision. Initialize the modules with `git submodule update --init`. To fetch a single project, append its path. Consult each project's license before redistribution or commercial use.

| Project | Pinned commit |
| --- | --- |
| [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | [`b5341c540fa6`](https://github.com/remotion-dev/remotion/commit/b5341c540fa6f515a60d1e67f921a239a9d85fab) |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | [`9ea2bce30fa0`](https://github.com/heygen-com/hyperframes/commit/9ea2bce30fa001db58b0324f051f77df3d99348a) |
| [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas) | [`7b91435c301d`](https://github.com/motion-canvas/motion-canvas/commit/7b91435c301d530351dcf5ebb91dd139c002e405) |
| [HBAI-Ltd/Toonflow-app](https://github.com/HBAI-Ltd/Toonflow-app) | [`4c38a988cf15`](https://github.com/HBAI-Ltd/Toonflow-app/commit/4c38a988cf15864603b322baa1cf23be2e4f1bad) |
| [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | [`637c86fd63af`](https://github.com/ManimCommunity/manim/commit/637c86fd63af247eee6adde55fb9280a8e2ac422) |
| [blender/blender](https://github.com/blender/blender) | [`f818f82a5730`](https://github.com/blender/blender/commit/f818f82a5730576738af8465d054771bfb3865cb) |
| [deenukhan/story-animator](https://github.com/deenukhan/story-animator) | [`6bff528fded9`](https://github.com/deenukhan/story-animator/commit/6bff528fded9753c30c56a90ac71926e5baf559f) |
| [opentoonz/opentoonz](https://github.com/opentoonz/opentoonz) | [`9392ed5b81b4`](https://github.com/opentoonz/opentoonz/commit/9392ed5b81b4af2c389f24a93bf15246f6644e2c) |
| [synfig/synfig](https://github.com/synfig/synfig) | [`c99434441c63`](https://github.com/synfig/synfig/commit/c99434441c6343021d0f4a1d4de388978699cce2) |
| [godotengine/godot](https://github.com/godotengine/godot) | [`a87a55fe557a`](https://github.com/godotengine/godot/commit/a87a55fe557a764fdf1f9f9f4e952e02b9b4342a) |
| [theatre-js/theatre](https://github.com/theatre-js/theatre) | [`6ea82b938ea4`](https://github.com/theatre-js/theatre/commit/6ea82b938ea49609489f6377ded693ccc6ee8f5b) |
| [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | [`bede03d25d23`](https://github.com/airbnb/lottie-web/commit/bede03d25d232826e0c9dca1733d542d8a7754fb) |
| [mermaid-js/mermaid](https://github.com/mermaid-js/mermaid) | [`c9388c43cfc4`](https://github.com/mermaid-js/mermaid/commit/c9388c43cfc4fd8105a4287499f8039b0f752369) |
| [pencil2d/pencil](https://github.com/pencil2d/pencil) | [`7d1f71966952`](https://github.com/pencil2d/pencil/commit/7d1f719669526b71b6b66916cb50a72fbf95a3bd) |
| [DanielSWolf/rhubarb-lip-sync](https://github.com/DanielSWolf/rhubarb-lip-sync) | [`9b9573cd21b2`](https://github.com/DanielSWolf/rhubarb-lip-sync/commit/9b9573cd21b253c9ba58739bbd1aa0b50b991bff) |
| [m-bain/whisperX](https://github.com/m-bain/whisperX) | [`8d8e43bf3698`](https://github.com/m-bain/whisperX/commit/8d8e43bf3698dd1df4b011c0f1a8dd1d468ae365) |
| [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | [`b70e72ce8a2e`](https://github.com/harry0703/MoneyPrinterTurbo/commit/b70e72ce8a2e1952e67de190d739acfdd39d8078) |
| [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | [`875fe0f45188`](https://github.com/Comfy-Org/ComfyUI/commit/875fe0f451880f1ea51a75fea0f2e830505c1f1e) |
| [Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2) | [`1ea34ff48f87`](https://github.com/Wan-Video/Wan2.2/commit/1ea34ff48f87168174e12956e200b1d908b1c5ff) |
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | [`840e827cc0ac`](https://github.com/FFmpeg/FFmpeg/commit/840e827cc0ac15e66d1e05620a87ef86a295154c) |
