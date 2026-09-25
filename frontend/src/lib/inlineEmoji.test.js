import { describe, it, expect } from 'vitest'
import { splitInlineEmoji } from './inlineEmoji'

describe('inline Douyin emoji', () => {
  it('renders the reported question emoji using a bundled asset', () => {
    const parts = splitInlineEmoji('[疑问]')
    expect(parts).toHaveLength(1)
    expect(parts[0].text).toBe('[疑问]')
    expect(parts[0].src).toBeTruthy()
    expect(parts[0].src).not.toMatch(/^https?:/)
  })
  it('preserves mixed text, newlines, adjacent emoji and unknown names', () => {
    const text = '你好[疑问][疑问]\n[不认识的表情]完'
    const parts = splitInlineEmoji(text)
    expect(parts.map(p => p.text).join('')).toBe(text)
    expect(parts.filter(p => p.src)).toHaveLength(2)
  })
  it('keeps HTML and unrecognized brackets as text, not image attributes', () => {
    const parts = splitInlineEmoji('<img src=x onerror=alert(1)>[constructor][__proto__]')
    expect(parts.every(p => !p.src)).toBe(true)
  })
  it('handles empty and plain text', () => {
    expect(splitInlineEmoji(null)).toEqual([])
    expect(splitInlineEmoji('hello')).toEqual([{text: 'hello'}])
  })
})
