// Uses the Python overlap baseline with the same tie order and query limit.
const stop = new Set(stopWords);
function words(text) {
  return (text.toLowerCase().match(/[a-z0-9]+/g) || []).filter(w => !stop.has(w));
}
function rank(query) {
  const keys = [...new Set(words(query))].slice(0, 40);
  return notes.map(note => {
    const tokens = new Set(words(note.title + ' ' + note.body));
    return {note, score: keys.filter(word => tokens.has(word)).length};
  }).filter(hit => hit.score > 0)
    .sort((a,b) => b.score - a.score)
    .slice(0,3)
    .map(hit => hit.note);
}
