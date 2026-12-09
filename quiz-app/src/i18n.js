import { createI18n } from 'vue-i18n';
import messages from './assets/translations';

export function resolveLocale(locale) {
  return typeof locale === 'string' && Object.hasOwn(messages, locale)
    ? locale
    : 'en';
}

export function createQuizI18n() {
  // Quiz JSON is structured data, rendered as text rather than message templates.
  return createI18n({
    legacy: false,
    globalInjection: true,
    locale: 'en',
    fallbackLocale: 'en',
  });
}
