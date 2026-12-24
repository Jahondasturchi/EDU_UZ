const BASE = import.meta.env.VITE_API_URL ?? '/api'

export class ApiError extends Error {
  constructor(status) {
    super(`API ${status}`)
    this.status = status
  }
}

async function get(path, signal) {
  const response = await fetch(BASE + path, { signal })
  if (!response.ok) throw new ApiError(response.status)
  return response.json()
}

async function post(path, body) {
  const response = await fetch(BASE + path, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  })
  const data = await response.json().catch(() => ({}))
  if (!response.ok) {
    const error = new ApiError(response.status)
    error.code = data.error
    throw error
  }
  return data
}

export const live = {
  create: (body) => post('/live/', body),
  info: (code, signal) => get(`/live/${code}/`, signal),
  host: (code, token, signal) => get(`/live/${code}/host/?token=${token}`, signal),
  hostAction: (code, token, action, extra) => post(`/live/${code}/host/${action}/`, { token, ...extra }),
  join: (code, name) => post(`/live/${code}/join/`, { name }),
  play: (code, token, signal) => get(`/live/${code}/play/?token=${token}`, signal),
  answer: (code, token, index, choice) => post(`/live/${code}/answer/`, { token, index, choice }),
  done: (code, token) => post(`/live/${code}/done/`, { token }),
}

export const api = {
  subjects: (lang, signal) => get(`/subjects/?lang=${lang}`, signal),
  plans: (slug, grade, lang, signal) =>
    get(`/subjects/${encodeURIComponent(slug)}/grades/${grade}/?lang=${lang}`, signal),
  plan: (id, signal) => get(`/plans/${id}/`, signal),
  lesson: (id, signal) => get(`/lessons/${id}/`, signal),
  material: (id, signal) => get(`/lessons/${id}/material/`, signal),
  test: (id, { count, scope }, signal) =>
    get(`/lessons/${id}/test/?count=${count}&scope=${scope}`, signal),
}
