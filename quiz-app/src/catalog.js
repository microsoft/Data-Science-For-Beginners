import messages from './assets/translations';

export function findQuiz(locale, id) {
  if (!/^(?:0|[1-9]\d*)$/.test(String(id))) return null;
  for (const group of Object.values(messages[locale] || {})) {
    const quiz = group.quizzes.find(candidate => String(candidate.id) === String(id));
    if (quiz) return { group, quiz };
  }
  return null;
}
