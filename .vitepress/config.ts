import { defineConfig } from 'vitepress'

const base = '/'
const origin = 'https://getkavka.github.io'

export default defineConfig({
  title: 'Kavka',
  srcDir: 'src',
  outDir: 'docs',
  base,
  cleanUrls: false,
  lastUpdated: false,
  locales: {
    root: { label: 'English', lang: 'en' },
    pl: { label: 'Polski', lang: 'pl' },
  },
  head: [
    ['link', { rel: 'icon', href: `${base}media/kavka.svg`, type: 'image/svg+xml' }],
    ['meta', { name: 'theme-color', content: '#f9f5eb' }],
  ],
  transformHead({ pageData }) {
    if (pageData.isNotFound) return
    const polish = pageData.relativePath.startsWith('pl/')
    const path = pageData.relativePath.replace(/^pl\//, '')
    const suffix = path === 'index.md' ? '' : path.replace(/\.md$/, '.html')
    const en = `${origin}${base}${suffix}`
    const pl = `${origin}${base}pl/${suffix}`
    return [
      ['link', { rel: 'canonical', href: polish ? pl : en }],
      ['link', { rel: 'alternate', hreflang: 'en', href: en }],
      ['link', { rel: 'alternate', hreflang: 'pl', href: pl }],
    ]
  },
})
