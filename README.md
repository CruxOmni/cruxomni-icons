# CruxOmni and CruxMail logos

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="cruxomni/svg/cruxomni-logo-dark.svg">
  <img src="cruxomni/svg/cruxomni-logo-light.svg" alt="CruxOmni" width="380">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="cruxmail/svg/cruxmail-logo-dark.svg">
  <img src="cruxmail/svg/cruxmail-logo-light.svg" alt="CruxMail" width="346">
</picture>

The official logo files of CruxOmni Group. Both logos share one emblem, and only the word changes.

- `cruxomni/`: the logo of CruxOmni Group
- `cruxmail/`: the logo of CruxMail, its email

## The three parts

Each brand's `svg/` folder holds the same parts. The file names start with the brand, like `cruxomni-logo-light.svg`.

| Part | File name | Use it for |
| --- | --- | --- |
| Full logo | `...-logo-*.svg` | Website top, sign-in pages, documents |
| Emblem only | `...-emblem-*.svg` | App icons, profile pictures, small or square spaces |
| Wordmark only | `...-wordmark-*.svg` | Where the name must be read, or the emblem is already close by |

Below 32 px, use `...-emblem-small-*.svg`. Its gaps are a little wider, so the pieces stay apart.

Each part comes in six kinds: `light`, `dark`, `contrast-light`, `contrast-dark`, `mono` (takes the colour of the text around it) and `white`.

## Colours

| Theme | Ink | Accent |
| --- | --- | --- |
| Light | `#0B2545` | `#0078D4` |
| Dark | `#FFFFFF` | `#00A4EF` |
| High contrast, light | `#000000` | `#004E8C` |
| High contrast, dark | `#FFFFFF` | `#6CCBFF` |

They are also in `brand/themes.v1.json`, for code.

## What is in each brand's folder

| Folder | Holds |
| --- | --- |
| `svg/` | Every part in every kind |
| `web/` | Browser tab icons, home screen icons, pictures for shared links. CruxMail also has a one-colour alert badge |
| `email/` | The logo and wordmark for email, at one and two times size. CruxMail also has the emblem, and `sender-logo.svg`, the picture mail services show beside the sender's name |
| `social/` | Square profile pictures |
| `print/` | PDF files and large pictures |
| `android/` | App icon with its themed version, and drawings for light and dark. CruxMail also has the alert icon and the opening screen |
| `ios/` | Asset catalogue with the app icon in light, dark and tinted. CruxMail also has the one-colour emblem and the opening screen's background |

Shared by both brands: `brand/` holds the colours and rules, and `source/` holds the shapes and the script that makes every file.

## Changing something

Change only `source/shapes.py` or `brand/themes.v1.json`, never a made file. Then run:

```bash
pip install cairosvg pillow
python3 source/build.py
python3 source/check.py
```

The rules for using the logo are in `brand/usage-rules.md`. The word Mail is set in Montserrat, a free font under the SIL Open Font License.
