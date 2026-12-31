[← Project Guide](README.md)

# Ingesting a New Module (Workflow)

This is the method that has worked well — follow it when ingesting a new source PDF.

1. **Plan first (plan mode).**
   List every file in the source folder first. Besides the TG and SW PDFs, it may hold the slide decks, decks for handouts, an image map, or a deck that is not in the PDFs. Agree with the user which files are the source, and settle that before writing.
   Read the *entire* source PDF up front (the TG pages, plus the trailing duplicate SW if present — ingest from the **TG** perspective and skip the SW duplicate).
   Read three things from it, not just the text:
   - the text of every page;
   - the links on every page, which carry video IDs and handout addresses that the text does not show;
   - the slide decks' own text, which can include editor notes placed outside the slides and so missing from the PDF. A note is not source content; ask the user before using one.
   ```python
   import fitz
   doc = fitz.open("path/to/{module}-tg.pdf")
   for pno, page in enumerate(doc, 1):
       print(pno, page.get_text())
       for link in page.get_links():
           if link.get("uri"): print(pno, "link:", link["uri"])
   ```
   Decide the slug, the chapter/section structure, and the worksheet split *before* writing.
   Confirm structure/naming/workflow decisions with the user in plan mode.

2. **Copy an existing module as the structural template.**
   `diaMuertos` is the most complete reference for book roots, frontmatter, module intro, worksheets, and `project.ptx` targets.
   Mirror its patterns instead of inventing structure.
   Chapters map to the source "Parts"; each activity `<section>` `<xi:include>`s one worksheet. If an activity has several workbook pages, they are the `<page>`s of that worksheet.

3. **Extract the PDF images for reference first.**
   Keep the source PDF outside this repository, in a local folder of your choice.
   Export every embedded image to a `{module}-tg-images/` folder next to it, so source images can be matched to `<image>` references as sections are completed.
   Use **PyMuPDF**, deduplicating by `xref` and compositing soft-mask alpha (plain `pdfimages` dumps hundreds of separate mask files):
   ```python
   import fitz, os
   doc = fitz.open("path/to/{module}-tg.pdf")
   out = "path/to/{module}-tg-images"; os.makedirs(out, exist_ok=True); seen = set()
   for pno in range(len(doc)):
       for info in doc[pno].get_images(full=True):
           xref, smask = info[0], info[1]
           if xref in seen: continue
           seen.add(xref)
           pix = fitz.Pixmap(doc, xref)
           if smask: pix = fitz.Pixmap(pix, fitz.Pixmap(doc, smask))
           if pix.colorspace and pix.colorspace.n >= 4: pix = fitz.Pixmap(fitz.csRGB, pix)
           if pix.width >= 8 and pix.height >= 8:
               pix.save(f"{out}/p{pno+1:02d}-x{xref:04d}-{pix.width}x{pix.height}.png")
   ```
   Filenames `p<page>-x<xref>-<w>x<h>.png` map each image to its source slide.
   As sections are finalized, copy the chosen files, under semantic names, into your local folder outside this repository, and clear the matching image TODOs.
   **By default every ingested image is restricted:** the `.ptx` gets a `\restrictedimage` placeholder at the image's printed size, never `<image source="…"/>` (see [Restricted images](conventions.md#restricted-images-restrictedimage-placeholders)).
   An image moves to `external/` only after its license is checked and allows sharing.
   If the source folder has an image map that gives each picture a checked license, those pictures go straight into `external/`, with their credits in the image attributions appendix. Take the files from the slide deck's media where they have a higher resolution than the PDF's.
   A handout exported from Google Slides can be very large. This makes it smaller and keeps its links (check a page afterwards):
   ```bash
   gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite -dPDFSETTINGS=/ebook -dAutoFilterColorImages=false \
      -dColorImageFilter=/DCTEncode -dColorImageResolution=150 -sOutputFile=small.pdf large.pdf
   ```

4. **Build the full structure in one pass, filled with verbatim source text — not empty shells.**
   Do the **whole module at once** (every chapter and worksheet), not one chapter at a time.
   Build to [File structure & naming](file-structure.md): the file layout, naming convention, frontmatter include order, and element hierarchy.
   Create every file (both book roots, frontmatter, module intro, all worksheets) with the *complete* container hierarchy (chapters, sections, `<introduction>`/`<objectives>`/Breakdown/Materials/Checklist, worksheet `<page>`/`<exercise>`), and fill each container with text transcribed from its mapped PDF page — in the **same pass** that creates the container (never scaffold hollow divisions and backfill prose later; a chapter with only a title/opener + a `PENDING: fill` TODO is exactly the empty shell this forbids).
   Every container must still satisfy the schema (an `<ol>`/`<ul>` needs ≥1 `<li>`, `<objectives>` ≥1 item, `<exercise>` a `<statement>`, each `<worksheet>` ≥1 `<page>` with a block).
   Keep each worksheet's parent division *structured* so the worksheet renders **numbered** — put pre-worksheet teacher prose in `<introduction>` and anything after it in `<conclusion>`, never as a bare sibling of the `<worksheet>`. See [Worksheet numbering](file-structure.md#worksheet-numbering-keep-the-parent-division-structured).

   **Do not use page number references (e.g. `p3-`, `p7-`) in `xml:id` values or filenames.**
   Use semantic names: `hawaii-ws-moreUnits`, `hawaii-ws-measuringTape.ptx` — never `ws-sw-p7-more-units` or `p3-measuring-tape.ptx`.

5. **Transcribe, do not invent.**
   Only source text; genuine gaps become TODOs; authored/non-verbatim prose is wrapped in `[[[ … ]]]` (see the faithful-ingestion convention below).
   Prefer restoring verbatim wording over paraphrasing.
   Every structural change from the source gets a TODO (see [Flag structural changes](#flag-structural-changes-with-a-todo) below).

6. **Review is a separate, later pass — not a mid-ingestion gate.**
   The initial ingestion is the single full pass of step 4: create and fill *every* chapter and worksheet before handing off.
   Do **not** stop after one chapter to wait for review, and do **not** leave placeholder/shell divisions in the meantime.
   The chapter-by-chapter review — reading, correcting, and refining each chapter against the source — happens **afterward**, done manually by the user over time (across later sessions, not in one go); it does not interleave with or gate the one-pass draft.

7. **Verify continuously.**
   `pretext build {module}-tg-web` and `pretext build {module}-sw-web` must compile clean after every file.
   Build with `-g` after adding or moving blocks near a `<latex-image>`: the picture files are named by their position, and a plain build does not make the new ones, so the picture goes missing (see [Asset (re)generation](building.md#asset-regeneration)).

8. **Defer decisions as TODOs, don't block the draft.**
   Unknown video IDs (`youtube="TODO"`), graph rendering (TikZ vs image), image attributions, SW page references, and source typos/inconsistencies are flagged and resolved in a later pass.

9. **Check the draft against [`conventions.md`](conventions.md) before handing it off.**
   First compare the text with the source by script: split the text of each PDF page into sentences, and list the ones that are not in the `.ptx` files. Each one should be a heading, a caption, a corrected typo, or a deliberate change.
   Then go through the new files once more, looking for these mistakes in particular:
   - A definition is a `<definition>`, not a quotation or a note.
   - `<term>` marks a word being introduced, `<alert>` a key phrase in bold, `<em>` other emphasis. Slide styling (italics, colors, capitals) is not emphasis.
   - A label at the start of a list item ("Voting:") is the item's `<title>`, or an `<alert>` if it is part of the sentence; it is never plain text.
   - No `<tabular>` used only for layout: a fill-in list is a `<ul>`, and two lists side by side are a `<sidebyside>`.
   - Every TODO renders (see [TODOs](conventions.md#todos-and-assemblages)), and every worksheet is numbered.

10. **Before publishing, check that the source is right.** This can be a later pass, after the draft. The published site leaves out the TODO notes but keeps the text, so a wrong claim would reach students. Do this for the handouts too, not only for the books.
    - **It agrees with itself**: times, names and rules are the same on every page, and in the Student Workbook.
    - **The rules work**: follow each game with its highest and lowest numbers. In Cities in Your Radar, a score could reach 13 on a chart that ends at 10.
    - **The links work**: open every link and read the title of the page. Some links look right but open another article.
    - **The facts are true and current**: find a source for each claim about a real place, person or program. Search for the claim itself, even if its link works.

    Write what you find in a TODO, with the source and a suggested correction, and add a "Before publishing" task to [`pending-tasks.md`](pending-tasks.md).

## Faithful ingestion: flag any non-verbatim text with `[[[ … ]]]`

Prose in an ingested module must be **verbatim from the source PDF**.
Any text you author that is *not* lifted from the source — connective sentences, paraphrases, inferred instructions, or a descriptive title you wrote to organize source content — must be wrapped in triple square brackets `[[[ … ]]]` so it is visible in the output and easy to find with grep (`grep -rn '\[\[\[' source/`).
Do **not** use per-sentence `<assemblage component="TODO">` for this (reserve TODOs for genuine open decisions/gaps).
Structural element `<title>`s that are project conventions (Checklist, Materials, Goals, Breakdown, Overview) and `<shortdescription>` alt text are inherently authored and are **not** marked.
Obvious source typos may be silently corrected; content-level source oddities (wrong-looking words/values) get a TODO, not a silent fix.
The marker is for text written during ingestion. Wording the user adds later is not marked.

## Flag structural changes with a TODO

Text is verbatim or marked; structure is as in the source or flagged. Give a TODO to every place where the book departs from the source's structure: content moved, merged, split, reordered or left out, two pages joined into one list, a heading replaced, a picture redrawn. Title these TODOs `Structure: …`, or ask a question when the right choice is unclear.

Do not flag the usual PreTeXt form of a slide element. A slide's answer box that becomes a `workspace` box, or a bold heading that becomes a `<title>`, is not a change.

How to write the TODOs themselves is in [TODOs](conventions.md#todos-and-assemblages).

Related conventions used heavily during ingestion:
[choose elements by meaning](conventions.md#elements-and-semantics),
[TODO assemblages](conventions.md#todos-and-assemblages), and
[images & media](conventions.md#images-and-media).
