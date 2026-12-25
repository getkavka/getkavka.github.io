export const navigation = {
  en: {
    skip: 'Skip to content',
    main: 'Main navigation',
    footer: 'Information',
    brandLine: 'A little order for recurring bills.',
    missing: 'Page not found',
    missingDetail: 'This page may have moved. Start from the Kavka homepage or visit Support.',
    pages: { '': 'Overview', 'faq.html': 'FAQ', 'support.html': 'Support', 'press.html': 'Press kit', 'privacy.html': 'Privacy', 'accessibility.html': 'Accessibility', 'terms.html': 'Terms' },
  },
  pl: {
    skip: 'Przejdź do treści',
    main: 'Nawigacja główna',
    footer: 'Informacje',
    brandLine: 'Porządek w cyklicznych opłatach.',
    missing: 'Nie znaleziono strony',
    missingDetail: 'Ta strona mogła zmienić adres. Wróć na stronę główną Kavki lub przejdź do pomocy.',
    pages: { '': 'O aplikacji', 'faq.html': 'FAQ', 'support.html': 'Pomoc', 'press.html': 'Dla mediów', 'privacy.html': 'Prywatność', 'accessibility.html': 'Dostępność', 'terms.html': 'Warunki' },
  },
} as const

export const primary = ['', 'faq.html', 'support.html'] as const
export const legal = ['privacy.html', 'accessibility.html', 'terms.html'] as const
