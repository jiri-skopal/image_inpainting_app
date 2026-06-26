# Desktop Application for Interactive Image Inpainting

Bachelor's thesis project at **Masaryk University, Faculty of Informatics**.

This repository accompanies the thesis [*Desktopová aplikace na interaktivní dokreslování obrazu*](https://is.muni.cz/th/spqba/). It contains a **PyQt6 desktop application** for interactive image inpainting: draw or load a mask, choose a method, and inpaint missing regions with visual feedback and optional error heatmaps.

## What this project does

**Image inpainting** fills in missing or damaged parts of an image using information from the surrounding area. This application wraps three complementary approaches in one GUI:

- **Recurrent Feature Reasoning (RFR)** — deep learning with pretrained models (Paris streetview, Places2, CelebA); strong on larger masks
- **Fast Marching method** — classical OpenCV inpainting; fast baseline
- **Bertalmio and Sapiro method** — PDE-based iterative inpainting with live semi-result previews

Beyond inpainting itself, the app supports mask painting, random masks, RMSE evaluation, heatmap overlays, and bundled sample images for quick testing.

The **RFR pretrained weights** (`paris.pth`, `places.pth`, `celeba.pth`) are not stored in this repository. Download them from the **thesis attachment** on the [thesis page](https://is.muni.cz/th/spqba/) and place them in `data/inpainting_methods/RFR_inpainting/checkpoint/`.

## Example

Patch-based inpainting (original → masked → inpainted):

| Original | Masked | Inpainted |
|:--------:|:------:|:---------:|
| ![Original](docs/examples/patch_based_01.png) | ![Masked](docs/examples/patch_based_02.jpg) | ![Inpainted](docs/examples/patch_based_03.png) |

## Quick start

From the repository root:

```bash
pip install -r requirements.txt
python image_inpainting.py
```

The reference environment used during development was **Python 3.8.10** and **pip 21.1.1**. GPU is optional; RFR runs on CPU but is slower.

For installation details, usage walkthrough, method parameters, and troubleshooting, see **[docs/Image_inpainting_documentation.pdf](docs/Image_inpainting_documentation.pdf)** (also available from the app menu: **Help → Documentation**).

## Project structure

```
.
├── image_inpainting.py          # Application entry point
├── requirements.txt             # Python dependencies
├── attribution.txt              # Third-party icon credits
├── docs/
│   ├── Image_inpainting_documentation.pdf
│   └── examples/                # README example images
└── data/
    ├── image_inpainting/        # GUI modules (menus, mask tools, inpainting UI)
    ├── inpainting_methods/      # RFR and Bertalmio–Sapiro implementations
    ├── test_images/             # Sample images and masks
    ├── icons/                   # UI icons
    └── legend/                  # Heatmap colour maps
```

## Citation

```bibtex
@misc{Skopal2024thesis,
  AUTHOR = "Skopal, Jiří",
  TITLE = "Desktopová aplikace na interaktivní dokreslování obrazu [online]",
  YEAR = "2024 [cit. 2026-06-26]",
  TYPE = "Bakalářská práce",
  SCHOOL = "Masarykova univerzita, Fakulta informatiky, Brno",
  NOTE = "SUPERVISOR : Martin Maška",
  URL = "https://is.muni.cz/th/spqba/",
}
```
