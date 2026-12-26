// From the site root: typst compile --root . --input lang=en scripts/press.typ src/public/press/en/kavka.pdf
#let lang = sys.inputs.at("lang")
#let copy = json("../.vitepress/theme/press.json").at(lang)
#let base = "../src/public/press/" + lang + "/"
#let url = "https://getkavka.github.io/" + (if lang == "pl" { "pl/" } else { "" }) + "press.html"
#let ink = rgb("241e40")
#let accent = rgb("573889")
#let paper = rgb("f9f5eb")
#let rule = .6pt + rgb("d7cebe")
#let display(size, body) = text(font: "Georgia", weight: "bold", size: size, top-edge: "bounds", bottom-edge: "bounds", body)
#let tag(body) = text(size: 9pt, weight: "bold", tracking: 1pt, fill: accent, upper(body))
#set document(title: copy.name + " | " + copy.sheet, author: "Kavka")
#set page(paper: "a4", fill: paper, margin: (x: 37pt, top: 30pt, bottom: 88pt), footer-descent: 24%, footer: [
  #line(length: 100%, stroke: rule)
  #v(6pt)
  #set text(size: 10pt)
  #grid(columns: (1fr, auto), column-gutter: 14pt,
    [*#copy.contact* \ #link("mailto:me@justsomebody.dev")[#text(fill: accent, underline[me\@justsomebody.dev])]],
    [*#copy.links* \ #link(url)[#text(fill: accent, underline(url.replace("https://", "")))]])
])
#set text(font: "Arial", size: 11.5pt, fill: ink, lang: lang, hyphenate: false)
#set par(leading: 5.2pt)
#grid(columns: (auto, 1fr, auto), column-gutter: 9pt, align: horizon,
  image("../src/public/media/kavka.svg", width: 48pt),
  display(32pt, "Kavka"), tag(copy.sheet))
#v(12pt)
#block(width: 100%, height: 233pt, fill: rgb("ffce63"), radius: 15pt, clip: true)[
  #place(top + right, dx: 52pt, dy: 39pt, circle(radius: 133pt, fill: rgb("cfeae0")))
  #place(left + horizon, dx: 20pt, block(width: 263pt)[
    #set par(leading: 5.2pt)
    #display(22pt, copy.headline)
    #v(9pt)
    #text(size: 16pt, font: "Georgia", copy.summary)
  ])
  #place(top + right, dx: -105pt, dy: 13pt, box(radius: 10pt, clip: true, stroke: 2pt + ink,
    image(base + "iphone-library.png", width: 95pt)))
  #place(top + right, dx: -19pt, dy: 67pt, box(radius: 20pt, clip: true, stroke: 3pt + rgb("323035"),
    image(base + "watch-renewals.png", width: 82pt)))
]
#v(12pt)
#display(19pt, copy.about)
#v(-5pt)
#copy.body
#v(8pt)
#table(columns: (98pt, 1fr), inset: (x: 0pt, y: 11pt), stroke: (x: none, y: rule),
  ..copy.facts.map(pair => (text(fill: accent, weight: "bold", pair.first()), pair.last())).flatten())
#v(1fr)
#block(width: 100%, fill: ink, inset: (x: 16pt, y: 16pt), radius: 11pt)[
  #set text(fill: white, size: 10pt)
  #show link: it => text(fill: rgb("ffda7e"), underline(it))
  #grid(columns: (1fr, auto), column-gutter: 16pt, align: horizon,
    [#display(14pt, copy.media) \ #copy.credit],
    link("https://getkavka.github.io/press/kavka-" + lang + ".zip")[*#copy.download (ZIP)*])
]
