# Layers Panel Tools

QGIS plugin that adds buttons to the toolbar of the existing Layers panel. Version **1.0.15**. There is no icon on the main QGIS toolbar, and the built-in Layers panel is not replaced.

- **Page:** https://yuyouhui.online/tools/qgis/layers-panel-tools/
- **Issues:** https://github.com/AutoFYQ323/layers-panel-tools/issues
- **QGIS:** 3.28 through 4.99 (Qt 5 and Qt 6)
- **License:** GNU GPL v2 (`layers_panel_tools/LICENSE`)
- **Languages:** 中文, English, Español, Français, Deutsch, العربية. The first open follows the QGIS interface language, then the system language; anything else starts in English. The choice is remembered. Arabic lays plugin windows out from right to left.
- **Data:** local project layers and files you choose. This plugin does not download data, sign in to a website, or call an external service.

## Publishing to the Youyu page

- Youyu project: `J:\123\youyu&waimaotong\01-有余-常改\` (command cheatsheet: `上传命令.md`, section "QGIS 插件 ZIP").
- slug: `layers-panel-tools`; the page is generated from `Converter\scripts\qgis_catalog.py`, and the download filename must match the zip filename.
- ZIP only (version/filename unchanged): `cd "J:\123\youyu&waimaotong\01-有余-常改\Converter"` then `.\scripts\upload_qgis_zip.ps1 -Slug layers-panel-tools -ZipPath "<zip path>"`.
- Copy or version changes: edit the `layers-panel-tools` entry in `qgis_catalog.py`, then run `.\deploy.ps1` in the Converter folder.
- SSH key auth is already configured (`SshKey` in `deploy.config.ps1`); uploads and deploys need no password.

## On by default (first install, 10)

Labels, layer manager, edit timeline, batch export, polygon select, feature count, visibility schemes, flash locate, layer actions, and class export. The settings button stays on.

A saved toolbar keeps its own checks. Basemap presets, batch select, solo, line marks, and custom field labels start off on a new install, together with multi-point draw line, line direction check, quick classify, field-mapping copy, organize, repair sources, find, show all, hide all, move, opacity, copy style, rename, copy files, color tags, scale check, and render check. The old “split by field into subset layers” button is gone. Writing one file per field value is class export.

## What 1.0.15 adds

- **Custom field labels** keep the font, buffer, and placement when the field changes. Rule-based labels are left unchanged.
- **Multi-point draw line** puts its temporary line in a group at the top of the layer tree. If you later move that group, it stays where you put it.
- **Copy layer** stays beside the original and keeps the full style.
- **Field-mapping copy** is a new toolbar tool, off by default. Load a source from a file (multi-select) or the clipboard, map fields, and copy into a target layer. The mapping lasts until QGIS closes. Source names show the feature count. In both layer lists, layers already in the project are green, and layers loaded from a file or the clipboard are red. Copying into a shapefile writes through the data provider, so new features get real ids.

## What 1.0.13 adds

- **System properties** are split into a layer page and a group page. Each page can reload the live right-click menu. QGIS submenus such as styles stay available after an item is moved into a group.
- **Third-party toolbar checkbox:** checked by default, so the other plugin’s toolbar button stays visible. Uncheck it and confirm to hide that button. Disabling or uninstalling this plugin from the Plugin Manager puts those buttons back. Menu-only actions are not added to a toolbar.
- **Visibility schemes** are stored only when you save one, and applied only when you click that scheme.
- **Batch export** can use the current map view or a drawn area, and can limit itself to layers checked in the Layers panel. The drawn area stays until you export, switch mode, draw again, or close the dialog. A count appears when the scope is not the whole layer.
- **Custom field labels** list the current vector layer’s fields. They start off the toolbar.
- **Multi-point draw line** keeps the same window size, uses about a quarter of the width for the layer list, and shows each layer’s feature count.
- **Deutsch** is available with the other five languages.

## What 1.0.12 adds (from 1.0.5)

- **Line direction check:** pick a start point and several line layers; join only when endpoints meet within the tolerance; reverse wrong segments from the results. Toolbar slot sits between multi-point draw line and organize; **off by default**. Settings use this plugin’s own ini only (`line_dir_free` / `line_dir_tolerance`).
- **Quick classify:** assign selected features from symbology classes; pin a layer to copy geometry from another layer then classify; optional skip-confirm and timed auto-save. Same toolbar area; **off by default**.
- **Multi-point draw line:** pick points by rectangle, polygon, or a drawn line; yellow numbered snap badges appear as soon as each snap is satisfied; lines write automatically after the pick (no separate Generate button). Optional deduplication against a required reference line layer; output to a temporary layer or a chosen line layer. Still on the toolbar before organize; now **off by default** like the two tools above.
- **Settings gear:** stays on the current Layers toolbar layout and is forced visible like other buttons (checkbox required on). Unmatched native tip:/slot: ids no longer wipe the whole saved toolbar order.
- **System properties:** reorder, hide, rename, and group layer right-click items; add this plugin’s layer tools and **third-party installed plugin actions** (toolbox scripts are not listed). Groups are collapsible and color-coded (up to 20). Menu and Toolbar checkboxes: for third-party actions, Toolbar only shows or hides the original top toolbar (PROC-style) and never hangs an icon on the Layers panel toolbar. Opening an empty list silently captures default right-click items; OK on a still-blank page does not overwrite a previously saved order.
- **Stability / i18n:** unload disconnects color-tag and multi-point project listeners; line-direction legend names, “reversed”, and start/end map labels follow the five UI languages.

Each button, and each function inside a multi-function button, can have its own title and keyboard shortcut. Shortcuts work only while the QGIS main window has focus. A shortcut already used by QGIS or by another button is refused, and the holder is named.

When only a category row is selected, solo, flash, and “toggle the selected category” act on that category. A selected layer row still acts on the whole layer.

## Install

1. Download [layers_panel_tools_1.0.15.zip](https://github.com/AutoFYQ323/layers-panel-tools/releases), or use the `layers_panel_tools` folder in this repository. The same zip is also on the page above, named `layers-panel-tools-1.0.15.zip`. You can also search for Layers Panel Tools in the QGIS plugin repository.
2. In QGIS: **Plugins → Manage and Install Plugins → Install from ZIP**.
3. Quit QGIS completely and open it again. Buttons are on the Layers panel toolbar. Settings is the last button on that bar.

## Develop

Run checks with the QGIS Python (this machine: QGIS 3.40.11):

```
python layers_panel_tools/check_i18n.py
python layers_panel_tools/self_test.py
```

`check_i18n.py` requires every user-visible sentence in 中文, English, Español, Français, Deutsch, and العربية. Pack with `python TEST/pack_release.py`. The zip is written in `TEST` and is not committed.
