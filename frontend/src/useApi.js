import { useEffect, useState } from 'react'

/** Load data with `load(signal)`; reloads when `deps` change, showing the old data meanwhile. */
export function useApi(load, deps) {
  const [state, setState] = useState({ data: null, error: null })
  useEffect(() => {
    const controller = new AbortController()
    load(controller.signal)
      .then((data) => setState({ data, error: null }))
      .catch((error) => {
        if (error.name !== 'AbortError') setState({ data: null, error })
      })
    return () => controller.abort()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps)
  return state
}
