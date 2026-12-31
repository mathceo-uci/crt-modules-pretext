[← Project Guide](README.md)

# Pending Tasks

## General (all modules, HTML)
- [ ] (Low priority, maybe later) **Add Math CEO branding to the HTML page footer** (idea, not started yet). Every HTML page ends with a footer (`<div id="ptx-page-footer">`) that currently shows the feedback button and the PreTeXt, Runestone, and MathJax logos. We'd like to add our own Math CEO logo and a short credit line there, and maybe remove the Runestone and MathJax logos. Notes for whoever picks this up:
  - There is no publication-file setting for the footer. PreTeXt builds its contents into the page and gives us no option to change them, so we have to override part of PreTeXt's HTML conversion.
  - The logo itself is easy: both publication files already declare `<brandlogo source="logo-mathceo_smallest.png" url="https://sites.ps.uci.edu/mathceo/"/>` for the top banner, and PreTeXt makes that image and link available to reuse.
  - There is a custom HTML stylesheet for the Student Workbook, `xsl/custom-html-sw.xsl`, wired into the `*-sw-web` targets. The footer would follow the same pattern: put the footer block in a stylesheet and point each `*-web` target at it (the Teaching Guide targets have none yet, so they would need one too). The styling (and hiding the two logos, if we decide to) would go in `custom-common.css`.
  - When writing the footer block, build the logo markup ourselves rather than calling PreTeXt's `brand-logo`: that one is written for the top banner and would repeat an HTML `id` that is already on the page.
  - Two things to decide first: what the credit line should say, and whether to keep or remove the PreTeXt, Runestone, and MathJax logos.


## Publishing and scripts (all modules)
- [ ] **Publish again the modules published before 2026-12-29.** Leaving out the TODO notes could make a picture go missing, with no error, on any page with a diagram after a note. `publish.py` now makes the missing pictures.
- [ ] **Try `scripts/watch.py` on Windows.** It is written to work there, but has only been tested on a Mac.

## Handouts built from the source (all modules)
- [ ] (Maybe later; it adds a new moving part) **Build some handout PDFs from the source instead of exporting them from Google Slides**, so a handout cannot drift from the book. Not started. Notes for whoever picks this up:
  - Picture handouts (such as the Time and Togetherness large graphic, graph cards and solution cards) would be standalone LaTeX files that reuse the book's picture code and data, with only their Settings changed. A script, or a step in `publish.py`, would compile them with pdflatex into `external/`. Each file can have its own page size, such as 11x17.
  - Text handouts (such as the Time and Togetherness Public Policy Questions) would be a PreTeXt `<handout>` in its own file. The Teaching Guide would include it, and a small print target per module would include the same file to make the PDF.
  - Card sets to cut out would also be standalone LaTeX files, if they share pictures with the book (such as the Symmetry in Ndebele Art shape cards and mini murals): a grid that repeats the book's pictures. Card sets that share nothing with the book can stay in Google Slides.
  - Cost: a folder for the standalone files, a build step, an extra print target for modules with text handouts, and notes in `building.md` and `customizations.md`.
  - Start with the Time and Togetherness large graphic, the handout most likely to drift: it shows the slides' chart, while the book draws the chart from the data.

## Repository license
- [ ] **Decide on a separate license for the code.** The whole repository is under CC BY-NC-SA 4.0 (`LICENSE`), but Creative Commons advises against using its licenses for software. The code (`scripts/`, `xsl/`, and similar) could go under a software license such as MIT, with CC BY-NC-SA kept for the curriculum content. If we do this, the README's License section should say which license covers which folders.


## Hawaii

## Palabras More, Palabras Less


## Día de los Muertos
- [ ] Add missing músico images (Bread Friends, Choco-Dos, TRI example, Plaza Mágica grid)
- [ ] Ingest Let's Play TG content (p. 39: Round 1, 2, 3 + Plaza Mágica note)
- [ ] Ingest Rooms TG content (sec-rooms in chap-more-counting)
- [ ] Add a cover, `external/diaMuertos-cover.pdf`. Until it exists, `publish.py` publishes the Student Workbook PDF without one. Credit it in the SW image attributions (see [Image attributions](conventions.md#image-attributions-appendix-image-attributions)).

## Los 4 Amigos
First-pass ingestion complete (both chapters + all four worksheets; `cuatroAmigos-tg-web` and `cuatroAmigos-sw-web` build clean, all worksheets numbered). Outstanding follow-ups:
- [ ] Add a cover, `external/cuatroAmigos-cover.pdf`. Until it exists, `publish.py` publishes the Student Workbook PDF without one. Credit it in the SW image attributions (see [Image attributions](conventions.md#image-attributions-appendix-image-attributions)).
- [ ] Supply image assets — remaining: `cuatroAmigos-tree-24worlds.png`. The source images are in the local `cuatroAmigos-tg-images/` folder (see [Ingesting a module](ingesting-a-module.md), step 3).
- [ ] Supply the `external/cuatroAmigos-blm-*.pdf` manipulative sheets (colored squares, friends & hobby cards, tally chart, mini-tables, large tree) and add point-of-use links (see the ch.1 Materials TODO).
- [ ] Decide tree rendering (TikZ vs image) for the 24-world solution tree (`ws-cuatroAmigos`, page 3 solution).
- [ ] Add YouTube IDs for the two overview videos (currently `youtube="TODO"`: A Traveling Puzzle, Cuatro Amigos — both "by Karl").
- [ ] Resolve flagged source oddities: phantom "Occupations" sub-activity (Overview p.6 only); activity-duration disagreements across slides (Viajeros 5/10; Cuatro Amigos 20/25/15); the Cuatro Amigos puzzle solution uses names Alana/Hank/Leyla/Shawn vs the activity's Axel/Ben/Cora/Dana.
- [ ] Decide whether to fold in the Presentation-slide extension Q&A (pp. 45–46, with worked answers) into `chap-challenges` (flagged as TODO there).
- [ ] Decide representation for the hobby icons (dancing/sports/reading/video games) in `ws-cuatroAmigos`. Emoji are ruled out project-wide (no print/Windows support), so they are kept as words; the open choice is whether to add them as images instead.
- [ ] Review the `[[[ … ]]]` non-verbatim insertion (`grep -rn '\[\[\[' source/cuatroAmigos-*.ptx` — currently just the blank-tree-scaffold note) and confirm or replace with source wording.

## A Better World?
The first draft has both books and all seven worksheets. Most open questions are TODO notes in the Teaching Guide. The other tasks are:
- [ ] Add a cover, `external/betterWorld-cover.pdf`. Until it exists, `publish.py` publishes the Student Workbook PDF without one. Credit it in the SW image attributions (see [Image attributions](conventions.md#image-attributions-appendix-image-attributions)).
- [ ] Fix the Our World in Data logo on page 2 of `external/betterWorld-blm-solutionsLarge.pdf`. It is cut off in the Google Slides file too.
- [ ] Write the More Insights activity (`sec-more-insights`). The source has one sentence for it.

## Time and Togetherness
The first draft has both books and all four worksheets. The CHALLENGES deck, which is not in the TG PDF, became the Challenges chapter. The module follows the TG and SW PDFs. The TG deck also has notes, outside the slides, about a revised "Ready" version of the deck; they are not used. Most open questions are TODO notes in the Teaching Guide. The other tasks are:
- [ ] Add a cover, `external/timeTogetherness-cover.pdf`. Until it exists, `publish.py` publishes the Student Workbook PDF without one. Credit it in the SW image attributions (see [Image attributions](conventions.md#image-attributions-appendix-image-attributions)).
- [ ] Write the Final Reflections activity (`sec-final-reflections`). The source has one sentence for it.
- [ ] Decide whether the Public Policy Questions need a handout. The source lists them as a set for the table but has no file for them. One could be cut from TG pp. 26–28 into `external/timeTogetherness-blm-policyQuestions.pdf`, or built from the source (see [Handouts built from the source](#handouts-built-from-the-source-all-modules)).
- [ ] Review the `[[[ … ]]]` text (`grep -rn '\[\[\[' source/timeTogetherness-*.ptx`).
- [ ] The graphs are drawn with pgfplots from Our World in Data's table, downloaded on 2026-12-19, in `source/tikz/timeTogetherness-data.tex`. The handouts show the chart as it was in the slides, so check that the two still agree.


## Regions & College
The first draft has both books and all five worksheets. It follows the TG and SW PDFs. The TG deck also has notes, outside the slides, about a revised "Ready" version of the deck; they are not used, and neither are the Spanish workbook and the coaching deck. Part 2 has no student pages, so it is only in the Teaching Guide. Most open questions are TODO notes in the Teaching Guide. The other tasks are:
- [ ] Add a cover, `external/regionsCollege-cover.pdf`. Until it exists, `publish.py` publishes the Student Workbook PDF without one. Credit it in the SW image attributions (see [Image attributions](conventions.md#image-attributions-appendix-image-attributions)).
- [ ] Confirm the authors in `source/regionsCollege-bibinfo.ptx`. They are copied from Time and Togetherness; the source does not name them.
- [ ] Decide on the two proposals for the heart-token exercise (`ex-heart-tokens`): a more real situation, and new amounts. They are TODO notes in the worksheet. Then write its solution.
- [ ] Write the missing solutions: the largest and smallest team (`ex-team-size`) and the tree (`ex-build-not-design`).
- [ ] Write the Recap and More Discussion activities (`sec-recap`, `sec-more-discussion`). The source has one or two sentences for each.
- [ ] Redo the video for A Venn Experiment. Its YouTube thumbnail shows a Nintendo character, which a still made for the module now covers.

## Symmetry in Ndebele Art
The first draft has both books and all four worksheets. It follows the TG and SW PDFs. The TG deck also has notes, outside the slides, about a revised "Ready" version of the deck; they are not used, and neither is the Spanish workbook. Most open questions are TODO notes in the Teaching Guide. The other tasks are:
- [ ] Add a cover, `external/ndebeleArt-cover.pdf`. Until it exists, `publish.py` publishes the Student Workbook PDF without one. Credit it in the SW image attributions (see [Image attributions](conventions.md#image-attributions-appendix-image-attributions)).
- [ ] Check the pictures recreated in TikZ against the slides. Still to check by the editor: the logical progression diagram of Part 1, and shape 8. The others have a TODO note for AF.
- [ ] **Before publishing**, find sources for the claims in "Symbolism, function, and meaning" (`sec-africa`), such as the meanings of the colors, or remove them. A TODO note there lists them, but the published site leaves out the notes and keeps the claims.
- [ ] Decide what to do with shape 8. It is in the solutions and the teacher notes, but not in the workbook or the cards.
- [ ] Write the missing solutions: the extra shape cards 11 to 20, and topic card 2.
- [ ] Consider building the handouts from the source (see [Handouts built from the source](#handouts-built-from-the-source-all-modules)): the topic cards as a PreTeXt `<handout>`, and the shape cards, extra shape cards and mini murals as standalone LaTeX files. For now a correction has to be made in Google Slides and exported again.
- [ ] Get the TikZ code of the shapes, the extra shapes and the mini-mural from AF, add it to the module and clean it up. The image map says they were drawn in TikZ, but `external/` has only pictures of them. (Also a TODO note in the module introduction.)
- [ ] Review the `[[[ … ]]]` text (`grep -rn '\[\[\[' source/ndebeleArt-*.ptx`).

## Cities in Your Radar
The first draft has both books and all three worksheets. It follows the TG and SW PDFs. The TG deck also has notes, outside the slides, about a revised "Ready" version of the deck; they are not used, and neither is the Spanish workbook. Most open questions are TODO notes in the Teaching Guide and the worksheets. The other tasks are:
- [ ] Add a cover, `external/citiesRadar-cover.pdf`. Until it exists, `publish.py` publishes the Student Workbook PDF without one. Credit it in the SW image attributions (see [Image attributions](conventions.md#image-attributions-appendix-image-attributions)).
- [ ] **Before publishing**, correct the city charts, `external/citiesRadar-blm-cityCharts.pdf`, in Google Slides and export them again. The TODO note at the start of City Olympics (`chap-city-olympics`) says what to change and gives new links.
- [ ] **Before publishing**, decide on "10 degrees hotter" in "Conversation Starters" (`sec-what-matters`). The TODO note there has the sources and a suggestion. The published site leaves out the note and keeps the claim.
- [ ] Consider building the city charts from the source (see [Handouts built from the source](#handouts-built-from-the-source-all-modules)). The book already draws four of them with the shared radar chart commands in `tikzPreamble.tex`.
- [ ] Review the `[[[ … ]]]` text (`grep -rn '\[\[\[' source/citiesRadar-*.ptx`).
