// From the site root: typst compile --root . --input lang=en scripts/press.typ src/public/press/en/kavka.pdf
#let lang = sys.inputs.at("lang")
#let copy = json("../.vitepress/theme/press.json").at(lang)
#let url = "https://getkavka.github.io/" + (if lang == "pl" { "pl/" } else { "" }) + "press.html"
#let ink = rgb("241e40")
#let purple = rgb("4a3279")
#let line = rgb("d7cebe")
#set document(title: copy.title, author: "Kavka")
#set page(paper: "a4", fill: rgb("f9f5eb"), margin: (x: 40pt, top: 36pt, bottom: 60pt), footer: [
  #set text(size: 9.5pt)
  #grid(columns: (1fr, auto), column-gutter: 12pt,
    [*#copy.contact* \ #link("mailto:me@justsomebody.dev")[me\@justsomebody.dev]],
    [*#copy.links* \ #link(url)[#url.replace("https://", "")]])
])
#set text(font: "Arial", size: 10.5pt, fill: ink, lang: lang)
#set par(leading: 4.1pt)
#show link: it => text(fill: purple, underline(it))
#let heading(label) = block(above: 13pt, below: 6pt, text(font: "Georgia", weight: "bold", size: 17pt, label))
#grid(columns: (auto, 1fr), gutter: 15pt, align: horizon,
  image("../src/public/media/kavka.svg", width: 67pt),
  [#text(size: 9pt, weight: "bold", tracking: 1pt, upper(copy.name)) \ #text(font: "Georgia", weight: "bold", size: 31pt, copy.title)])
#v(5pt)
#block(width: 100%, fill: rgb("ffce63"), inset: 14pt, radius: 10pt)[
  #set par(leading: 5pt)
  #text(font: "Georgia", size: 14pt, copy.summary)
]
#heading(copy.about)
#copy.body
#v(3pt)
#table(columns: (100pt, 1fr), inset: (x: 0pt, y: 7pt), stroke: (x: none, y: .6pt + line),
  ..copy.facts.map(pair => (strong(pair.first()), pair.last())).flatten())
#v(4pt)
#block(width: 100%, fill: rgb("e8defa"), inset: 14pt, radius: 10pt)[
  #text(font: "Georgia", size: 15pt, weight: "bold", copy.demoTitle)
  #parbreak()
  #copy.demo
  #parbreak()
  #copy.demoNote
]
#v(9pt)
#grid(columns: (1fr, 1fr, 1fr), gutter: 9pt,
  ..("ipad-calendar", "mac-insights", "mac-household").map(name => [
    #link(url)[#image("../src/public/press/" + lang + "/" + name + ".png", width: 100%, height: 115pt, fit: "contain")]
    #align(center)[#text(size: 9pt, copy.captions.at(name))]
  ]))
