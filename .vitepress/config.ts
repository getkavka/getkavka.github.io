import { defineConfig } from 'vitepress'
import press from './theme/press.json'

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
    const url = polish ? pl : en
    const locale = polish ? 'pl' : 'en'
    const social: NonNullable<typeof pageData.frontmatter.head> = []
    if (path === 'index.md' || path === 'press.md') {
      const { headline, title: pressTitle } = press[locale]
      const title = `${path === 'press.md' ? pressTitle : 'Kavka'} · ${headline}`
      const image = `${origin}${base}press/${locale}/kavka.png`
      social.push(
        ['meta', { property: 'og:type', content: 'website' }],
        ['meta', { property: 'og:url', content: url }],
        ['meta', { property: 'og:title', content: title }],
        ['meta', { property: 'og:description', content: pageData.description }],
        ['meta', { property: 'og:image', content: image }],
        ['meta', { property: 'og:image:alt', content: `Kavka · ${headline}` }],
        ['meta', { property: 'og:image:width', content: '1600' }],
        ['meta', { property: 'og:image:height', content: '900' }],
        ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
      )
    }
    return [
      ['link', { rel: 'canonical', href: url }],
      ['link', { rel: 'alternate', hreflang: 'en', href: en }],
      ['link', { rel: 'alternate', hreflang: 'pl', href: pl }],
      ...social,
    ]
  },
})
