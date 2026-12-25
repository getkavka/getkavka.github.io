<script setup lang="ts">
import { computed } from 'vue'
import press from './press.json'

const props = defineProps<{ locale: keyof typeof press }>()
const copy = computed(() => press[props.locale])
const folder = computed(() => `/press/${props.locale}`)
const documents = ['invoice-pl', 'annex-pl', 'contract-en']
</script>

<template>
  <div class="press">
    <h1>{{ copy.title }}</h1>
    <p class="lead">{{ copy.summary }}</p>
    <div class="bundle">
      <img src="/press/kavka-mac.png" alt="" width="124" height="124">
      <div>
        <div class="downloads">
          <a class="button" :href="`/press/kavka-${locale}.zip`" download>{{ copy.download }} (ZIP)</a>
          <a :href="`${folder}/kavka.txt`" download>{{ copy.text }} (TXT)</a>
          <a :href="`${folder}/kavka.pdf`">{{ copy.sheet }} (PDF)</a>
        </div>
        <p>{{ copy.contents }}</p>
      </div>
    </div>
    <p><strong>{{ copy.contact }}:</strong> <a href="mailto:me@justsomebody.dev">me@justsomebody.dev</a></p>
    <a class="feature" :href="`${folder}/kavka.png`" download>
      <img :src="`${folder}/kavka.png`" width="1600" height="900" alt="">
      {{ copy.feature }} · 1600 × 900 · PNG
    </a>
    <h2>{{ copy.about }}</h2>
    <p>{{ copy.body }}</p>
    <dl>
      <div v-for="[term, detail] in copy.facts" :key="term">
        <dt>{{ term }}</dt>
        <dd>{{ detail }}</dd>
      </div>
    </dl>
    <h2>{{ copy.media }}</h2>
    <p>{{ copy.credit }}</p>
    <div class="gallery">
      <a v-for="(caption, file) in copy.captions" :key="file" :href="`${folder}/${file}.png`" download>
        <img :src="`${folder}/${file}.png`" alt="" loading="lazy" decoding="async">
        {{ caption }} · PNG
      </a>
    </div>
    <div class="film">
      <video controls playsinline preload="none" :poster="`${folder}/iphone-contract.png`"
        :aria-label="copy.video" :src="`${folder}/kavka.mp4`"></video>
      <div>
        <h3>{{ copy.demoTitle }}</h3>
        <p>{{ copy.demo }}</p>
        <a :href="`${folder}/kavka.mp4`" download>{{ copy.video }} (MP4, 19 s)</a>
      </div>
    </div>
    <h2>{{ copy.art }}</h2>
    <div class="downloads icons">
      <a href="/press/kavka-ios.png" download><img src="/press/kavka-ios.png" alt="" width="56" height="56">iOS (PNG)</a>
      <a href="/press/kavka-mac.png" download><img src="/press/kavka-mac.png" alt="" width="56" height="56">macOS (PNG)</a>
      <a href="/media/kavka.svg" download><img src="/media/kavka.svg" alt="" width="56" height="51">{{ copy.logo }} (SVG)</a>
    </div>
    <h2>{{ copy.samples }}</h2>
    <p>{{ copy.demoNote }}</p>
    <div class="downloads">
      <a v-for="(file, i) in documents" :key="file" :href="`/press/${file}.pdf`">{{ copy.documents[i] }} · PDF</a>
    </div>
  </div>
</template>

<style scoped>
.lead { font: 1.4rem/1.45 var(--display); }
.bundle {
  display: grid;
  grid-template-columns: 18% 1fr;
  align-items: center;
  gap: 1rem;
  margin-block: 1.5rem;
  padding: 1.3rem;
  border-radius: 1.3rem;
  background: var(--lilac);
  font-size: .96rem;
}
.downloads {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: .4rem 1.2rem;
  margin-block: .8rem;
}
.downloads a { display: inline-flex; gap: .55rem; align-items: center; min-height: 44px; font-weight: 650; }
.bundle .downloads { margin-top: 0; }
.icons img { border-radius: .65rem; }
dl div {
  display: grid;
  grid-template-columns: 22% 1fr;
  padding-block: .7rem;
  border-top: 1px solid var(--line);
}
dt { font-weight: 700; }
dd { margin: 0; }
.feature { display: block; font-size: .9rem; font-weight: 650; }
.feature img { display: block; width: 100%; height: auto; margin-bottom: .6rem; border-radius: 1rem; }
.film { display: grid; grid-template-columns: 24% 1fr; gap: 1.5rem; align-items: center; margin-top: 2rem; }
.film video { width: 100%; aspect-ratio: 886/1920; border-radius: 1rem; background: var(--ink); }
.film h3 { margin-top: 0; }
.gallery {
  display: grid;
  grid-template-columns: repeat(12, minmax(0, 1fr));
  gap: 1.2rem .85rem;
  margin-block: 1.2rem;
  font-size: .88rem;
  font-weight: 650;
}
.gallery a { grid-column: span 3; }
.gallery a:nth-child(n+5) { grid-column: span 4; }
.gallery img {
  width: 100%;
  aspect-ratio: 976/2124;
  object-fit: contain;
  background: var(--lilac);
  box-sizing: border-box;
  padding: .5rem;
  border-radius: .7rem;
  margin-bottom: .45rem;
}
.gallery a:nth-child(n+5) img { aspect-ratio: 4/3; }
@media (max-width: 39rem) {
  .film { grid-template-columns: 1fr; gap: 1rem; }
  .film video { width: min(60%, 14rem); justify-self: center; }
  .bundle, dl div { grid-template-columns: 1fr; }
  .bundle > img { display: none; }
  .gallery a { grid-column: span 6; }
  .gallery a:nth-child(n+5) { grid-column: span 12; }
}
</style>
