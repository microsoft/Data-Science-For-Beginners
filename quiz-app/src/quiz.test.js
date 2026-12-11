import { afterEach, describe, expect, it, vi } from 'vitest';
import { createApp, nextTick } from 'vue';
import { createMemoryHistory } from 'vue-router';
import App from './App.vue';
import { createQuizI18n } from './i18n';
import { createQuizRouter } from './router';
import messages from './assets/translations';
import { findQuiz } from './catalog';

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
  const englishQuizzes = Object.values(messages.en).flatMap(group => group.quizzes);

  it('has a complete unique English catalog and unambiguous answer keys', () => {
    expect(englishQuizzes.map(quiz => quiz.id).sort((a, b) => a - b)).toEqual(
      Array.from({ length: 40 }, (_, index) => index),
    );
    expect(englishQuizzes.flatMap(quiz => quiz.quiz)).toHaveLength(120);
    for (const quiz of englishQuizzes) {
      expect(quiz.title.trim()).not.toBe('');
      expect(quiz.quiz.length).toBeGreaterThan(0);
      for (const question of quiz.quiz) {
        expect(question.questionText.trim()).not.toBe('');
        expect(question.answerOptions.length).toBeGreaterThan(1);
        expect(new Set(question.answerOptions.map(option => option.answerText)).size).toBe(question.answerOptions.length);
        expect(question.answerOptions.filter(option => option.isCorrect === 'true')).toHaveLength(1);
        for (const option of question.answerOptions) {
          expect(option.answerText.trim()).not.toBe('');
          expect(['true', 'false']).toContain(option.isCorrect);
        }
      }
    }
  });

  it.each(englishQuizzes)('completes quiz $id only after every correct answer', async (quiz) => {
    await open(`/quiz/${quiz.id}?loc=en`);
    expect(element.querySelector('h1').textContent).toBe(quiz.title);
    for (const question of quiz.quiz) {
      const buttons = element.querySelectorAll('button');
      buttons[question.answerOptions.findIndex(option => option.isCorrect === 'false')].click();
      await nextTick();
      expect(element.querySelector('.error')).not.toBeNull();
      expect(element.querySelector('h2').textContent).toBe(question.questionText);
      expect(element.querySelector('.complete')).toBeNull();
      buttons[question.answerOptions.findIndex(option => option.isCorrect === 'true')].click();
      await nextTick();
    }
    expect(element.querySelector('.complete')).not.toBeNull();
    expect(element.querySelector('button')).toBeNull();
    expect(element.querySelector('.error')).toBeNull();
  });

  it('accepts numeric measurements, not category labels, for a histogram', async () => {
    await open('/quiz/19?loc=en');
    const question = element.querySelector('h2').textContent;
    const answer = text => [...element.querySelectorAll('button')]
      .find(button => button.textContent.trim() === text);

    answer('both of the above').click();
    await nextTick();
    expect(element.querySelector('.error')).not.toBeNull();
    expect(element.querySelector('h2').textContent).toBe(question);

    answer('numeric').click();
    await nextTick();
    expect(element.querySelector('.error')).toBeNull();
    expect(element.querySelector('h2').textContent).not.toBe(question);
  });

  it.each(['-1', '40', '9999', '00', '1.5', 'word', 'Infinity'])('recovers from invalid quiz ID %s', async (id) => {
    expect(findQuiz('en', id)).toBeNull();
    const router = await open(`/quiz/${id}?loc=en`);
    expect(element.textContent).toContain('Sorry, wrong number!');
    expect(element.querySelector('.card')).toBeNull();
    element.querySelector('a:last-child').click();
    await vi.waitFor(() => expect(router.currentRoute.value.name).toBe('home'));
    expect(element.querySelectorAll('.link')).toHaveLength(40);
  });

  it('derives progression from the quiz data rather than a fixed three questions', async () => {
    const quiz = englishQuizzes[0];
    const original = quiz.quiz;
    quiz.quiz = [original[0]];
    try {
      await open('/quiz/0');
      element.querySelectorAll('button')[original[0].answerOptions.findIndex(option => option.isCorrect === 'true')].click();
      await nextTick();
      expect(element.querySelector('.complete')).not.toBeNull();
    } finally {
      quiz.quiz = original;
    }
  });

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
