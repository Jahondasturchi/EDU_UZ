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
