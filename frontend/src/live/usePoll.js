import { useEffect, useRef, useState } from 'react'

/**
 * Call `load(signal)` now and then every `ms` while `active`.
 * Returns { data, error, refresh }; a failed poll keeps the last data and is retried.
 */
export function usePoll(load, ms, active = true) {
  const [state, setState] = useState({ data: null, error: null })
  const loadRef = useRef(load)
  const tickRef = useRef(() => {})
  useEffect(() => {
    loadRef.current = load
  })
  useEffect(() => {
    if (!active) return undefined
    const controller = new AbortController()
    let timer
    const tick = async () => {
      clearTimeout(timer)
      try {
        const data = await loadRef.current(controller.signal)
        if (!controller.signal.aborted) setState({ data, error: null })
      } catch (error) {
        if (controller.signal.aborted) return
        setState((old) => ({ ...old, error }))
        if (error.status === 403 || error.status === 404) return
      }
      if (!controller.signal.aborted) timer = setTimeout(tick, ms)
    }
    tickRef.current = tick
    tick()
    return () => {
      controller.abort()
      clearTimeout(timer)
    }
  }, [ms, active])
  return { ...state, refresh: () => tickRef.current() }
}

/** Seconds left, counted down locally between server updates. */
export function useCountdown(serverSeconds) {
  const [left, setLeft] = useState(serverSeconds)
  useEffect(() => {
    setLeft(serverSeconds)
    if (serverSeconds == null) return undefined
    const started = Date.now()
    const id = setInterval(
      () => setLeft(Math.max(0, serverSeconds - Math.floor((Date.now() - started) / 1000))),
      250,
    )
    return () => clearInterval(id)
  }, [serverSeconds])
  return left
}
