import { afterEach, describe, expect, it, vi } from 'vitest';
import { createApp, nextTick } from 'vue';
import { createMemoryHistory } from 'vue-router';
import App from './App.vue';
import { createQuizI18n } from './i18n';
import { createQuizRouter } from './router';
import messages from './assets/translations';

const { document, Event } = globalThis;
let app;
let element;

async function open(path, base = '/') {
  const router = createQuizRouter(createMemoryHistory(base));
  await router.push(path);
  await router.isReady();
  element = document.createElement('div');
  document.body.append(element);
  app = createApp(App).use(createQuizI18n()).use(router);
  app.mount(element);
  await nextTick();
  return router;
}

afterEach(() => {
  app?.unmount();
  element?.remove();
});

describe('quiz migration', () => {
  it.each(['en', 'es', 'fr'])('loads %s deep links and preserves locale on Home', async (locale) => {
    const router = await open(`/quiz/0?loc=${locale}`);
    const quiz = messages[locale][0].quizzes[0];
    expect(element.querySelector('h1').textContent).toBe(quiz.title);
    expect(element.querySelector('h2').textContent.trim()).toBe(quiz.quiz[0].questionText);

    element.querySelector('.navlink').click();
    await vi.waitFor(() => expect(router.currentRoute.value.name).toBe('home'));
    expect(router.currentRoute.value.query.loc).toBe(locale);
    expect(element.querySelectorAll('.link').length).toBe(
      Object.values(messages[locale]).flatMap(group => group.quizzes).length,
    );
    expect(element.querySelector('.link').getAttribute('href')).toBe(`/quiz/0?loc=${locale}`);
  });

  it.each(['unknown', '__proto__', 'constructor', 'es&loc=fr'])(
    'falls back safely for locale query %s',
    async (locale) => {
      await open(`/quiz/0?loc=${locale}`);
      expect(element.querySelector('h1').textContent).toBe(messages.en[0].quizzes[0].title);
      expect(element.querySelector('select').value).toBe('en');
    },
  );

  it('handles wrong answers, progression, completion, and route reuse', async () => {
    const router = await open('/quiz/0');
    const group = messages.en[0];
    const quiz = group.quizzes[0];
    const clickAnswer = async (question, correct) => {
      const index = question.answerOptions.findIndex(option => option.isCorrect === String(correct));
      element.querySelectorAll('button')[index].click();
      await nextTick();
    };

    await clickAnswer(quiz.quiz[0], false);
    expect(element.querySelector('.error').textContent).toBe(group.error);
    expect(element.querySelector('h2').textContent.trim()).toBe(quiz.quiz[0].questionText);
    for (const question of quiz.quiz) {
      expect(element.querySelector('h2').textContent.trim()).toBe(question.questionText);
      await clickAnswer(question, true);
    }
    expect(element.querySelector('.error')).toBeNull();
    expect(element.querySelector('.complete').textContent).toBe(group.complete);

    await router.push('/quiz/1');
    await nextTick();
    expect(element.querySelector('.complete')).toBeNull();
    expect(element.querySelector('h2').textContent.trim()).toBe(group.quizzes[1].quiz[0].questionText);
  });

  it('switches locale reactively without losing the quiz route', async () => {
    const router = await open('/quiz/0?loc=en');
    element.querySelector('button').click();
    await nextTick();
    const select = element.querySelector('select');
    select.value = 'es';
    select.dispatchEvent(new Event('change'));
    await vi.waitFor(() => expect(router.currentRoute.value.query.loc).toBe('es'));
    expect(router.currentRoute.value.params.id).toBe('0');
    expect(element.querySelector('h2').textContent.trim()).toBe(
      messages.es[0].quizzes[0].quiz[0].questionText,
    );
    await router.push('/quiz/0?loc=fr');
    await nextTick();
    expect(element.querySelector('h1').textContent).toBe(messages.fr[0].quizzes[0].title);
  });

  it('preserves the history base and catches unknown paths', async () => {
    const router = await open('/?loc=es', '/quizzes/');
    expect(element.querySelector('.link').getAttribute('href')).toBe('/quizzes/quiz/0?loc=es');
    await router.push('/not-a-quiz');
    await nextTick();
    expect(element.textContent).toContain('Sorry, wrong number!');
    expect(element.querySelector('.card')).toBeNull();
  });
});
