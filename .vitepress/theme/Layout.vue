<script setup lang="ts">
import { computed } from 'vue'
import { Content, useData, withBase } from 'vitepress'
import Home from './Home.vue'
import { legal, navigation, primary } from './labels'

const { lang, page } = useData()
const locale = computed(() => lang.value === 'pl' ? 'pl' : 'en')
const other = computed(() => locale.value === 'en' ? 'pl' : 'en')
const labels = computed(() => navigation[locale.value])
const suffix = computed(() => {
  const path = page.value.relativePath.replace(/^pl\//, '')
  return page.value.isNotFound || path === 'index.md' ? '' : path.replace(/\.md$/, '.html')
})
const home = computed(() => !suffix.value && !page.value.isNotFound)
function url(path: string, language = locale.value) {
  return withBase(`/${language === 'pl' ? 'pl/' : ''}${path}`)
}
</script>

<template>
  <a class="skip-link" href="#main">{{ labels.skip }}</a>
  <header class="top">
    <div class="wrap top-inner">
      <a class="wordmark" :href="url('')">
        <img :src="withBase('/media/kavka.svg')" alt="" width="36" height="33">
        Kavka
      </a>
      <nav class="main-nav" :aria-label="labels.main">
        <a v-for="item in primary" :key="item" :href="url(item)"
          :aria-current="!page.isNotFound && suffix === item ? 'page' : undefined">{{ labels.pages[item] }}</a>
        <a class="language" :href="url(suffix, other)" :lang="other" :hreflang="other">
          {{ other === 'pl' ? 'Polski' : 'English' }}
        </a>
      </nav>
    </div>
  </header>
  <main id="main" :class="home ? undefined : 'document-main'" tabindex="-1">
    <Home v-if="home" :locale="locale" />
    <article v-else-if="page.isNotFound" class="document">
      <h1>{{ labels.missing }}</h1>
      <p>{{ labels.missingDetail }}</p>
      <a :href="url('')">{{ labels.pages[''] }}</a>
    </article>
    <Content v-else as="article" :class="suffix === 'press.html' ? 'press-page' : 'document'" />
  </main>
  <footer class="footer">
    <div class="wrap footer-inner">
      <div>
        <a class="wordmark" :href="url('')">Kavka</a>
        <p>{{ labels.brandLine }}</p>
      </div>
      <nav :aria-label="labels.footer">
        <a v-for="item in [...legal, 'support.html', 'press.html'] as const" :key="item" :href="url(item)"
          :aria-current="suffix === item ? 'page' : undefined">{{ labels.pages[item] }}</a>
      </nav>
    </div>
  </footer>
</template>
