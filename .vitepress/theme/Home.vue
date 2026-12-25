<script setup lang="ts">
import { computed } from 'vue'
import { withBase } from 'vitepress'
import { product } from './product'

const props = defineProps<{ locale: keyof typeof product }>()
const copy = computed(() => product[props.locale])
const store = computed(() => props.locale === 'pl' ? import.meta.env.VITE_STORE_PL : import.meta.env.VITE_STORE_EN)
const phoneFeatures = ['contract', 'household'] as const
const picture = (name: string) => withBase(`/media/${props.locale}-${name}.webp`)
const route = (page: string) => withBase(`/${props.locale === 'pl' ? 'pl/' : ''}${page}.html`)
</script>

<template>
  <div class="wrap home">
    <section class="hero" aria-labelledby="hero-title">
      <div class="hero-copy">
        <p class="eyebrow">{{ copy.eyebrow }}</p>
        <h1 id="hero-title">{{ copy.headline }}</h1>
        <p class="intro">{{ copy.intro }}</p>
        <div class="hero-actions">
          <a v-if="store" class="button" :href="store">{{ copy.download }} <span aria-hidden="true">↗</span></a>
          <a :class="{ button: !store }" href="#features">{{ copy.explore }} <span aria-hidden="true">↓</span></a>
          <a v-if="!store" :href="route('faq')">{{ copy.faq }}</a>
        </div>
        <p class="platforms">{{ copy.platforms }}</p>
      </div>
      <figure class="hero-figure">
        <div class="hero-stage">
          <span class="stage-label" aria-hidden="true">{{ copy.library }}</span>
          <img class="stage-bird" :src="withBase('/media/kavka.svg')" alt="" width="221" height="202">
          <img class="stage-screen" :src="picture('library')" :alt="copy.libraryAlt" width="660" height="952" fetchpriority="high">
        </div>
        <figcaption>{{ copy.screenshots }}</figcaption>
      </figure>
    </section>

    <section id="features" class="features" aria-labelledby="features-title">
      <p class="eyebrow">{{ copy.featuresLabel }}</p>
      <h2 id="features-title">{{ copy.featuresHeading }}</h2>
      <article class="calendar feature">
        <div class="feature-copy">
          <p class="eyebrow">{{ copy.calendar.label }}</p>
          <h3>{{ copy.calendar.title }}</h3>
          <p>{{ copy.calendar.text }}</p>
        </div>
        <div class="calendar-media">
          <img :src="picture('calendar')" :alt="copy.calendar.alt" width="1360" height="896" loading="lazy" decoding="async">
        </div>
      </article>
      <div class="feature-grid">
        <article v-for="name in phoneFeatures" :key="name" class="feature phone-feature" :class="name">
          <div class="feature-copy">
            <p class="eyebrow">{{ copy[name].label }}</p>
            <h3>{{ copy[name].title }}</h3>
            <p>{{ copy[name].text }}</p>
          </div>
          <img :src="picture(name)" :alt="copy[name].alt" width="660" height="952" loading="lazy" decoding="async">
        </article>
      </div>
    </section>

    <section class="privacy-band" aria-labelledby="privacy-title">
      <div>
        <p class="eyebrow">{{ copy.privacyLabel }}</p>
        <h2 id="privacy-title">{{ copy.privacyHeading }}</h2>
      </div>
      <div>
        <p>{{ copy.privacyText }}</p>
        <a :href="route('privacy')">{{ copy.privacyLink }} <span aria-hidden="true">→</span></a>
      </div>
    </section>
  </div>
</template>
