export function createLinks(characters, letters) {
  const ids = new Map(characters.map((name, id) => [name, id]));
  if (ids.size !== characters.length) {
    throw new Error("Character names must be unique");
  }
  return letters.map((letter) => {
    if (!ids.has(letter.from) || !ids.has(letter.to)) {
      throw new Error(`Unknown character in letter ${letter.letter_num}: ${letter.from} → ${letter.to}`);
    }
    return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
  });
}
