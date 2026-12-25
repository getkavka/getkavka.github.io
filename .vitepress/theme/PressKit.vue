<script setup lang="ts">
import { computed } from 'vue'
import press from './press.json'

const props = defineProps<{ locale: keyof typeof press }>()
const copy = computed(() => press[props.locale])
const folder = computed(() => `/press/${props.locale}`)
const documents = ['invoice-pl', 'annex-pl', 'contract-en']
const artwork = computed(() => [
  ['/press/kavka-ios.png', 'iOS', 'PNG'],
  ['/press/kavka-mac.png', 'macOS', 'PNG'],
  ['/media/kavka.svg', copy.value.logo, 'SVG'],
])
</script>

<template>
  <div class="press">
    <header class="masthead split">
      <div>
        <h1>{{ copy.title }}</h1>
        <p class="lead">{{ copy.summary }}</p>
        <a class="button" :href="`/press/kavka-${locale}.zip`" download>{{ copy.download }} · ZIP</a>
        <p class="meta">{{ copy.contents }}</p>
      </div>
      <a class="cover" :href="`${folder}/kavka.png`" download>
        <img :src="`${folder}/kavka.png`" width="1600" height="900" alt="">
        <span>{{ copy.feature }} <small>1600 × 900 · PNG</small></span>
      </a>
    </header>
    <div class="resources">
      <a :href="`${folder}/kavka.pdf`">{{ copy.sheet }} <small>PDF</small></a>
      <a :href="`${folder}/kavka.txt`" download>{{ copy.text }} <small>TXT</small></a>
      <span>{{ copy.contact }} <a href="mailto:me@justsomebody.dev">me@justsomebody.dev</a></span>
    </div>
    <section class="split about">
      <div><h2>{{ copy.about }}</h2><p>{{ copy.body }}</p></div>
      <dl>
        <div v-for="[term, detail] in copy.facts" :key="term"><dt>{{ term }}</dt><dd>{{ detail }}</dd></div>
      </dl>
    </section>
    <section>
      <h2>{{ copy.media }}</h2>
      <p class="meta">{{ copy.credit }}</p>
      <div class="gallery">
        <a v-for="(caption, file) in copy.captions" :key="file" :href="`${folder}/${file}.png`" download>
          <span class="stage"><img :src="`${folder}/${file}.png`" alt="" loading="lazy" decoding="async"></span>
          <span class="caption"><small>{{ caption.split(' · ')[0] }} · PNG</small>{{ caption.split(' · ')[1] }}</span>
        </a>
      </div>
    </section>
    <section class="story">
      <video controls playsinline preload="none" :poster="`${folder}/iphone-contract.png`" :aria-label="copy.video" :src="`${folder}/kavka.mp4`"></video>
      <div>
        <h2>{{ copy.demoTitle }}</h2>
        <p>{{ copy.demo }}</p>
        <a class="movie" :href="`${folder}/kavka.mp4`" download>{{ copy.video }} · MP4, 19 s</a>
        <h3>{{ copy.samples }}</h3>
        <p>{{ copy.demoNote }}</p>
        <div class="files"><a v-for="(file, i) in documents" :key="file" :href="`/press/${file}.pdf`">{{ copy.documents[i] }} · PDF</a></div>
      </div>
    </section>
    <section>
      <h2>{{ copy.art }}</h2>
      <div class="art">
        <a v-for="[path, label, type] in artwork" :key="path" :href="path" download>
          <img :src="path" alt="" width="76" height="76">{{ label }}<small>{{ type }}</small>
        </a>
      </div>
    </section>
  </div>
</template>

<style scoped>
.press { max-width: 75rem; margin-inline: auto; --space: clamp(2.5rem, 5vw, 4.5rem); }
.masthead { align-items: center; }
.split { display: grid; grid-template-columns: 5fr 6fr; gap: 2rem clamp(2rem, 5vw, 5rem); }
h1, h2, h3 { text-wrap: balance; }
h1 { font-size: clamp(2.6rem, 4.6vw, 4rem); line-height: 1.05; }
h2 { font-size: clamp(2rem, 3.2vw, 2.85rem); line-height: 1.12; margin-bottom: 1rem; }
h3 { font-size: 1.55rem; margin-bottom: .6rem; }
.lead { font: 1.3rem/1.48 var(--display); margin-block: 1.3rem 1.6rem; }
.meta { color: var(--muted); font-size: .95rem; max-width: 68ch; }
a { font-weight: 650; }
.button { display: inline-flex; align-items: center; min-height: 3rem; margin-bottom: .9rem; }
small { color: var(--muted); font: 600 .8rem/1.5 var(--body); letter-spacing: .035em; }
.cover, .gallery a, .art a { display: block; text-decoration: none; color: var(--ink); }
.cover img { display: block; width: 100%; height: auto; border: 1px solid var(--line); border-radius: 1.25rem; }
.cover span, .resources, .resources span, .files { display: flex; align-items: center; flex-wrap: wrap; gap: .45rem 1.2rem; }
.cover span { justify-content: space-between; margin-top: .8rem; font-size: .95rem; }
.resources { margin-top: 2rem; padding-block: 1.15rem; border-block: 1px solid var(--line); gap: .6rem 2rem; }
.resources span { margin-left: auto; gap: .2rem .7rem; }
.resources small { margin-left: .3rem; }
section { margin-top: var(--space); }
.about { padding-bottom: var(--space); border-bottom: 1px solid var(--line); }
.about p, .story p { font-size: 1.05rem; line-height: 1.7; }
dl, dd { margin: 0; }
dl > div { display: grid; grid-template-columns: 7rem 1fr; gap: 1rem; }
dl > div + div { border-top: 1px solid var(--line); padding-top: .9rem; margin-top: .9rem; }
dt { font-weight: 700; }
.gallery, .art { display: grid; gap: 1.5rem clamp(.8rem, 1.6vw, 1.5rem); margin-top: 1.6rem; }
.gallery { grid-template-columns: repeat(12, minmax(0, 1fr)); }
.gallery a { grid-column: span 3; }
.stage { display: grid; place-items: center; aspect-ratio: 3/5; padding: 8%; background: var(--lilac); border-radius: 1.1rem; grid-template: minmax(0, 1fr) / minmax(0, 1fr); }
.stage img { width: 100%; height: 100%; object-fit: contain; min-height: 0; }
.gallery a:nth-child(4) .stage { background: var(--gold); padding: 17%; }
.gallery a:nth-child(n+5) { grid-column: span 4; }
.gallery a:nth-child(n+5) .stage { aspect-ratio: 4/3; background: var(--mint); padding: 5%; }
.caption, .caption small { display: block; }
.caption { margin-top: .85rem; line-height: 1.4; }
.caption small { margin-bottom: .2rem; }
.cover:hover span, .gallery a:hover .caption, .art a:hover { text-decoration: underline; }
.story { display: grid; grid-template-columns: 28% 1fr; gap: var(--space); align-items: center; padding: clamp(1.3rem, 4vw, 3.5rem); background: var(--white); border: 1px solid var(--line); border-radius: 1.5rem; }
.story video { width: 100%; max-width: 17rem; justify-self: center; aspect-ratio: 886/1920; border-radius: 1.2rem; background: var(--ink); }
.movie { display: inline-block; margin-block: 1rem; }
.story h3 { border-top: 1px solid var(--line); padding-top: 1.4rem; margin-top: .5rem; }
.files { margin-top: 1rem; font-size: .95rem; }
.art { grid-template-columns: repeat(3, 1fr); }
.art a { display: flex; align-items: center; gap: 1rem; padding: 1.25rem; border-radius: 1rem; background: var(--white); border: 1px solid var(--line); }
.art img { object-fit: contain; border-radius: .9rem; }
.art small { margin-left: auto; }
@media (max-width: 60rem) {
  .split { grid-template-columns: 1fr; }
  .resources span { margin: 0; flex-basis: 100%; }
  .art a { padding: .8rem; gap: .65rem; }
  .art img { width: 48px; height: 48px; }
  .gallery a { grid-column: span 6; }
  .stage { aspect-ratio: 2/3; }
  .story { gap: 2rem; }
}
@media (max-width: 44rem) {
  .art, .story { grid-template-columns: 1fr; }
  .art { gap: .7rem; }
  .story video { width: 68%; }
  .gallery a:nth-child(n+5) { grid-column: span 12; }
  .caption { font-size: .95rem; }
  dl > div { grid-template-columns: 1fr; gap: .25rem; }
  .resources { column-gap: 1rem; }
  .files { align-items: start; flex-direction: column; }
}
</style>
