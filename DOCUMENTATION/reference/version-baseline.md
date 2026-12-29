[← Project Guide](../README.md)

# Version Baseline & Re-check Log

Every override, workaround, and "stock PreTeXt does X" claim in this documentation was written against a specific PreTeXt version.
Stock behavior changes between releases, so a hack that is required today may become unnecessary — or wrong — after an upgrade.
This file records the baseline the claims were verified against, and gives a script to re-check them so the overrides can be retired when upstream fixes them.

## Baseline

- **PreTeXt CLI:** 2.57.0
- **Stock core:** commit `34afc8027a3bc3f5efd64dba86ac1265556dc4d0` (bundled in the CLI as `resources/core.zip`)
- **Verified:** 2026-12-01
- **Result:** every override/workaround below was **confirmed still required** at this version, and every "closed list / stock behavior" claim was **confirmed still accurate**.

So each such statement in the docs should be read as *"…as of PreTeXt 2.57.0."*
When you upgrade the CLI, re-run the script below; anything that changes from `STILL-PRESENT` to `GONE` is a fix that can now be dropped from `xsl/custom-latex.xsl` or `external/latex/customPreambleLate.tex`.

## Verified claims

Line numbers are for core `34afc80` and will change over time; the re-check script searches by pattern, not by line number, so it keeps working when they move.

| Claim in the docs | Where in our docs | Stock anchor (core `34afc80`) | Status @ 2.57.0 |
|---|---|---|---|
| Stock wraps every latex-image in `\resizebox{\linewidth}{!}` (our XSL drops it → native-size print) | [custom-latex.xsl](../../xsl/custom-latex.xsl), [latex-images](../conventions.md#latex-image-and-tikz) | `pretext-latex-common.xsl:7562` | STILL-PRESENT → override still required |
| Stock wraps `tabular[ancestor::sidebyside]` in `\noindent\resizebox`, with a `\par` before and after it (our XSL emits the table alone) | [custom-latex.xsl](../../xsl/custom-latex.xsl), [tables](../conventions.md#tables) | `pretext-latex-common.xsl` template `match="tabular[ancestor::sidebyside]"` (`:7660`) | STILL-PRESENT → override still required |
| Stock `mode="workspace"` emits invisible `\rule{\ptxworkspacestrutwidth}{h}` (our XSL emits `\workspacebox`) | [custom-latex.xsl](../../xsl/custom-latex.xsl) | `pretext-latex-common.xsl:2229` | STILL-PRESENT → override still required |
| Print `\workspacebox` draws with `workspaceboxstyle` (from `tikzPreamble.tex` via docinfo's `<latex-image-preamble>`); stock emits that preamble whenever it is non-empty, **not** only when the document uses `<latex-image>` | [customPreambleLate.tex](../../external/latex/customPreambleLate.tex), [tikzPreamble.tex](../../source/tikz/tikzPreamble.tex) | `pretext-latex-common.xsl:2030` (`latex-image-support`, gated on `$latex-image-preamble`) | SAFE → coupling holds while `docinfo.ptx` keeps a non-empty `<latex-image-preamble>` |
| Stock hardcodes the fill-in rule at `0.3pt` and builds `\ptxfillintext` from `textstyle` (preamble restates it for `\ptxfillinrule`) | [latex-preamble decisions](latex-preamble-decisions.md) | `pretext-latex-common.xsl:2202` (def), `:2211`/`:2214` (`0.3pt`) | STILL-PRESENT → override still required |
| Stock `backcolophonstyle` uses `left/right skip=0.15\textwidth` (preamble widens to `0.08`) | [customPreambleLate.tex](../../external/latex/customPreambleLate.tex) | `pretext-latex-common.xsl:3058` | STILL-PRESENT → override still required |
| Print tabular width is decided per **cell** (`test="p"` → `m{…\linewidth}`), not per column | [tables](../conventions.md#tables) | `pretext-latex-common.xsl:8129`, `:8434` | STILL-PRESENT → claim accurate |
| Stock print sets the bold of a header cell only when the cell has no `<p>` (our XSL adds it to `row[@header = 'yes']/cell/p`). If stock starts to do it, drop ours | [custom-latex.xsl](../../xsl/custom-latex.xsl), [tables](../conventions.md#tables) | `pretext-latex-common.xsl:8434` (the `test="p"` branch, which has no `\bfseries`) | STILL-PRESENT → override still required |
| `<icon>` has a closed list of **exactly 22** names; `youtube` is not one | [images-media](../conventions.md#images-and-media) | `pretext-common.xsl` `<iconinfo name="…">` (22 unique) | STILL 22 → claim accurate |
| Two colophons share the name because core defines a single `string-id='colophon'` | [authors-credits](../conventions.md#authors-and-credits) | `xsl/localizations/en-US.xml:270` | STILL single → claim accurate |
| Stock HTML sets `b-division-companion-chunks` to `true()`, so a chapter introduction gets its own page (our SW HTML sets it back to `false()` and overrides `mode="intermediate"` to show the introduction on the chapter page) | [customizations.md](../customizations.md#chapter-introduction-on-the-chapter-page-xslcustom-html-swxsl), [custom-html-sw.xsl](../../xsl/custom-html-sw.xsl) | `pretext-html.xsl` (`b-division-companion-chunks` set `true()`; `mode="intermediate"` template) | STILL-PRESENT → override still required |
| Stock loads the monospace font only when `b-needs-mono-font` is true, which `<c>`, `<pre>`, `<program>` and similar set but `<url>` does not (our print XSL sets the variable to `true()` for every book). If the variable is renamed, the override silently stops working | [customizations.md](../customizations.md#print--latex-emitted-latex-overrides-xslcustom-latexxsl), [custom-latex.xsl](../../xsl/custom-latex.xsl) | `pretext-latex-common.xsl:91` (`b-needs-mono-font`) | STILL-PRESENT → override still required |
| Stock HTML lays a side-by-side out as a grid with two rows and sets a figure or table panel to `display: contents`, so its caption goes in the second row; beside a text panel the caption lands below all the text (our CSS sets such a panel back to `display: block` in a row that has a text panel). If the classes `sbsrow`, `sbspanel`, `figure-like` or `table-like` are renamed, the rule silently stops working | [customizations.md](../customizations.md#html--css-externalcsscustom-commontgswcss), [custom-common.css](../../external/css/custom-common.css) | `css/components/chunks/_sidebyside.scss` (`.sbspanel:has(.figure-like, .table-like)`) | STILL-PRESENT → override still required |
| Stock prints `<definition>` with the arguments name, title, creator, label, and a `definitionstyle` without a box (our preamble restates the box as `\renewtcolorbox{definition}` with the same four arguments). If the arguments change, the title or label goes wrong | [customPreambleLate.tex](../../external/latex/customPreambleLate.tex), [definitions](../conventions.md#definitions) | `pretext-latex-common.xsl` (`mode="environment"` template that matches `&DEFINITION-LIKE;`) | STILL-PRESENT → override still required |
| Stock HTML draws `<note>` and `<definition>` without a box and shows their name and number (our CSS draws a box and shows only the title). If the classes `note remark-like`, `definition definition-like`, `type` or `codenumber` are renamed, the rules silently stop working | [customizations.md](../customizations.md#html--css-externalcsscustom-commontgswcss), [custom-common.css](../../external/css/custom-common.css), [custom-tg.css](../../external/css/custom-tg.css) | `css/targets/html/default-modern/_chunks-default.scss` (`.remark-like`, `.definition-like`) | STILL-PRESENT → override still required |
| Stock HTML leaves space below a list inside a paragraph, which pushes the next term of a description list down but not its definition (our CSS removes that space) | [customizations.md](../customizations.md#html--css-externalcsscustom-commontgswcss), [custom-common.css](../../external/css/custom-common.css) | `css/components/elements/_lists.scss` (`.para > :is(ol, ul)`) | STILL-PRESENT → override still required |
| Stock HTML puts a video's `preview` image and its player in one box, and marks the player `hidden-content`, but no stock rule hides that class inside a video box, so the player covers the image (our CSS hides it until the click). If stock adds such a rule, drop ours; if `video-box` or `hidden-content` are renamed, ours silently stops working | [customizations.md](../customizations.md#html--css-externalcsscustom-commontgswcss), [custom-common.css](../../external/css/custom-common.css) | `xsl/pretext-html.xsl` (`mode="media-embed"` template for `@youtube`) | STILL-PRESENT → override still required |
| Stock print puts an image in a box as wide as its `@width`, computed by the `mode="layout-parameters"` template (our XSL overrides that template for a latex-image, so the box is always as wide as the text and the native-size picture stays centered). If the mode or its `left-margin`, `width` and `right-margin` elements are renamed, a wide picture with a small `@width` prints off center | [custom-latex.xsl](../../xsl/custom-latex.xsl), [latex-images](../conventions.md#latex-image-and-tikz) | `pretext-common.xsl:4170` | STILL-PRESENT → override still required |
| Stock HTML stretches every picture to its `@width`, set as an inline style on `.image-box` (our CSS gives the pictures in `generated/latex-image/` one scale instead). If the class `image-box` or that folder is renamed, the rule silently stops working. If the SVG files start to give their size in points (`width="248pt"`), multiply `--tikz-scale` by 3/4 | [custom-common.css](../../external/css/custom-common.css), [latex-images](../conventions.md#a-latex-image-keeps-its-native-size) | `css/targets/html/default-modern` (`.image-box img`), `pretext-html.xsl` | STILL-PRESENT → override still required |

### Not verified against core (version-stamped, but a different kind of claim)

- **Measured settings (not stock behavior)**: the decision to leave hyphenation on, "micro-typography packages changed nothing", the wide-margin choice, and the 1.5em last-resort stretch were *measured on our own SW content under PreTeXt 2.49.1*, not read from stock core.
  Re-measure these if the content or fonts change, not just when the CLI is upgraded.
- **External bugs**: the Safari worksheet print-preview blank pages (a WebKit bug) are outside PreTeXt core; a CLI upgrade will not fix them.
- **Inherent design**: "`*-print` targets emit `.tex` only" follows from `format="latex"` and is not a bug that will change.
- **Publication-file element**: the `<tableofcontents>` vs `<toc>` claim is about the publication schema, not the source schema (`pretext.rng`), so the re-check script does not cover it.

## Re-check script

Run after upgrading the PreTeXt CLI.
It extracts the bundled core and greps for each stock pattern the overrides depend on.
`STILL-PRESENT` = keep the override; `GONE` = upstream may have changed — inspect, and retire the override if so.

```bash
# 1. Print installed version and extract its bundled core
pretext --version
PKG=$(python3 -c "import pretext, os; print(os.path.dirname(pretext.__file__))")
TMP=$(mktemp -d); unzip -q "$PKG/resources/core.zip" -d "$TMP"
X=$(ls -d "$TMP"/pretext-*/xsl); LOC="$X/localizations"   # resolve the glob to a real path

chk(){ if rg -q "$2" "$1" 2>/dev/null; then echo "STILL-PRESENT  $3"; else echo "GONE?          $3"; fi; }

chk "$X/pretext-latex-common.xsl" '\\resizebox\{\\linewidth\}\{!\}'                       "latex-image resizebox wrapper (custom-latex.xsl override)"
chk "$X/pretext-latex-common.xsl" 'match="tabular\[ancestor::sidebyside\]"'               "sidebyside tabular resizebox (custom-latex.xsl override)"
chk "$X/pretext-latex-common.xsl" 'ptxworkspacestrutwidth'                                "workspace invisible strut (custom-latex.xsl override)"
chk "$X/pretext-latex-common.xsl" 'newcommand\{\\ptxfillintext\}'                         "fillin text macro / 0.3pt rule (preamble override)"
chk "$X/pretext-latex-common.xsl" 'left skip=0.15.textwidth, right skip=0.15.textwidth'   "backcolophon 0.15 insets (preamble override)"
chk "$X/pretext-latex-common.xsl" 'test="p"'                                              "tabular per-cell width (and the header bold: see that branch by eye)"
echo -n "icon names (expect 22): "; rg -o '<iconinfo name="[^"]+"' "$X/pretext-common.xsl" | sort -u | wc -l
chk "$LOC/en-US.xml"              "string-id='colophon'"                                  "single colophon localization"
chk "$X/pretext-html.xsl"         'name="b-division-companion-chunks" select="true'       "chapter-intro-as-own-page opt-in (custom-html-sw.xsl override)"
chk "$X/pretext-latex-common.xsl" 'name="b-needs-mono-font"'                              "monospace font variable (custom-latex.xsl override)"
chk "$X/../css/components/chunks/_sidebyside.scss" 'sbspanel:has\(\.figure-like, \.table-like\)' "side-by-side caption row (custom-common.css override)"
chk "$X/pretext-latex-common.xsl" 'DEFINITION-LIKE;" mode="tcb-style"'                    "definition without a box in print (preamble override)"
chk "$X/../css/targets/html/default-modern/_chunks-default.scss" '\.definition-like'       "note and definition boxes (custom CSS override)"
chk "$X/../css/components/elements/_lists.scss" '\.para > :is\(ol, ul\)'                  "space below lists (custom-common.css override)"
chk "$X/pretext-html.xsl"         '<div class="hidden-content">'                          "video player over its preview image (custom-common.css override)"
chk "$X/pretext-common.xsl"       'match="image.*mode="layout-parameters"'              "image box width from @width (custom-latex.xsl override)"
```
