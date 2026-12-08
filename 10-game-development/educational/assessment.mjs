/** Pure assessment logic. Actual curriculum and questions remain project-local. */
export function grade(questions, responses) {
  if (!Array.isArray(questions) || !(responses instanceof Map)) throw new TypeError('Invalid assessment');
  const ids = new Set();
  let correct = 0;
  let answered = 0;
  for (const q of questions) {
    if (!q || typeof q.id !== 'string' || !q.id || ids.has(q.id) ||
        !Array.isArray(q.options) || q.options.length < 2 ||
        !q.options.every(x => typeof x === 'string' && x.length > 0) ||
        new Set(q.options).size !== q.options.length || !q.options.includes(q.answer)) {
      throw new TypeError('Invalid or duplicate question');
    }
    ids.add(q.id);
    if (!responses.has(q.id)) continue;
    const answer = responses.get(q.id);
    if (!q.options.includes(answer)) throw new TypeError('Invalid response');
    answered++;
    if (answer === q.answer) correct++;
  }
  for (const id of responses.keys()) if (!ids.has(id)) throw new TypeError('Unknown question');
  const total = questions.length;
  return Object.freeze({ total, answered, correct, incorrect: answered - correct,
    unanswered: total - answered, percent: total ? correct * 100 / total : null });
}
