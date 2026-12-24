/**
 * Tiny formula parser for graphs: "2*sin(x)+x^2/3". It builds a function from a fixed
 * grammar and never runs the text as code, so formulas from the server are safe to draw.
 */
const FUNCS = {
  sin: Math.sin, cos: Math.cos, tan: Math.tan, sqrt: Math.sqrt, abs: Math.abs,
  exp: Math.exp, ln: Math.log, log: Math.log10,
}
const CONSTS = { pi: Math.PI, e: Math.E }

export function compile(source) {
  const text = String(source).toLowerCase().replace(/\s+/g, '').replace(/,/g, '.')
  let pos = 0
  const peek = () => text[pos]
  const fail = () => {
    throw new Error(`formula: ${source}`)
  }

  function primary() {
    const ch = peek()
    if (ch === '(') {
      pos++
      const inner = sum()
      if (peek() !== ')') fail()
      pos++
      return inner
    }
    const number = /^\d+(\.\d+)?/.exec(text.slice(pos))
    if (number) {
      pos += number[0].length
      const value = Number(number[0])
      return () => value
    }
    const word = /^[a-z]+/.exec(text.slice(pos))
    if (!word) fail()
    pos += word[0].length
    const name = word[0]
    if (name in FUNCS) {
      if (peek() !== '(') fail()
      const arg = primary()
      return (v) => FUNCS[name](arg(v))
    }
    if (name in CONSTS) return () => CONSTS[name]
    if (name === 'x' || name === 'y' || name === 't') return (v) => v[name] ?? 0
    return fail()
  }
  function power() {
    const base = primary()
    if (peek() === '^') {
      pos++
      const exponent = unary()
      return (v) => base(v) ** exponent(v)
    }
    return base
  }
  function unary() {
    if (peek() === '-') {
      pos++
      const value = unary()
      return (v) => -value(v)
    }
    if (peek() === '+') pos++
    return power()
  }
  function product() {
    let left = unary()
    for (;;) {
      const op = peek()
      if (op === '*' || op === '/') {
        pos++
        const a = left
        const b = unary()
        left = op === '*' ? (v) => a(v) * b(v) : (v) => a(v) / b(v)
      } else if (op !== undefined && /[a-z0-9(]/.test(op)) {
        // implicit multiplication: 2x, 3sin(x), x(x+1)
        const a = left
        const b = unary()
        left = (v) => a(v) * b(v)
      } else return left
    }
  }
  function sum() {
    let left = product()
    while (peek() === '+' || peek() === '-') {
      const op = text[pos++]
      const a = left
      const b = product()
      left = op === '+' ? (v) => a(v) + b(v) : (v) => a(v) - b(v)
    }
    return left
  }
  const fn = sum()
  if (pos !== text.length) fail()
  return fn
}

/** Round axis steps: 1, 2, 5 times a power of ten. */
export function niceStep(span, target = 8) {
  const raw = span / target
  const pow = 10 ** Math.floor(Math.log10(raw))
  const unit = raw / pow
  return (unit < 1.5 ? 1 : unit < 3.5 ? 2 : unit < 7.5 ? 5 : 10) * pow
}

export const fmt = (n) => String(Math.round(n * 1000) / 1000).replace('.', ',')
