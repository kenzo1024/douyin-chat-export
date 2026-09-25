import names from './inlineEmojiMap.json'

const images = import.meta.glob('../assets/douyin-emoji/*.png', {
  eager: true, query: '?url', import: 'default',
})

// Only known, bundled names become images. Everything else stays literal text.
export function splitInlineEmoji(text) {
  const source = String(text ?? '')
  const parts = []
  let cursor = 0
  for (const match of source.matchAll(/\[[^\[\]\r\n]{1,40}\]/g)) {
    const filename = Object.hasOwn(names, match[0]) ? names[match[0]] : null
    const src = filename && images[`../assets/douyin-emoji/${filename}`]
    if (!src) continue
    if (match.index > cursor) parts.push({ text: source.slice(cursor, match.index) })
    parts.push({ text: match[0], src })
    cursor = match.index + match[0].length
  }
  if (cursor < source.length) parts.push({ text: source.slice(cursor) })
  return parts
}
