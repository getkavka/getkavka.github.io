// Render a 1600 × 900 editorial image with --ppi 144.
#let lang = sys.inputs.at("lang")
#let copy = json("../.vitepress/theme/press.json").at(lang)
#let base = "../src/public/press/" + lang + "/"
#set page(width: 800pt, height: 450pt, margin: 0pt, fill: rgb("f9f5eb"))
#place(top + left, dx: 360pt, dy: -170pt, circle(radius: 278pt, fill: rgb("ffce63")))
#place(top + left, dx: -98pt, dy: 155pt, circle(radius: 246pt, fill: rgb("cfeae0")))
#place(top + left, dx: 42pt, dy: 17pt, grid(
  columns: (auto, auto), column-gutter: 10pt, align: horizon,
  image("../src/public/media/kavka.svg", width: 52pt),
  text(font: "Georgia", weight: "bold", size: 36pt, top-edge: "bounds", bottom-edge: "bounds", fill: rgb("241e40"), "Kavka"),
))
#place(top + left, dx: 42pt, dy: 74pt,
  text(font: "Georgia", weight: "bold", size: 22pt, top-edge: "bounds", bottom-edge: "bounds", fill: rgb("241e40"), copy.headline))
#let screen(name, x, y, w, radius) = {
  let img = image(base + name + ".png", width: w)
  for i in range(1, 7) {
    place(top + left, dx: x - i * 1pt, dy: y + 6pt - i * 1pt, box(inset: i * 1pt, radius: radius + i * 1pt, fill: rgb("241e4007"), hide(img)))
  }
  place(top + left, dx: x - 2pt, dy: y - 2pt, box(inset: 2pt, radius: radius + 2pt, fill: rgb("241e40"), img))
}
#screen("ipad-calendar", 44pt, 98pt, 423pt, 7pt)
#screen("iphone-library", 431pt, 48pt, 164pt, 16pt)
#screen("iphone-deadline", 614pt, 48pt, 164pt, 16pt)
