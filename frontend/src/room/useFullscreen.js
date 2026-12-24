import { useCallback, useEffect, useRef, useState } from 'react'

/** Fullscreen state for one element: [ref, isFullscreen, toggle]. */
export function useFullscreen() {
  const ref = useRef(null)
  const [active, setActive] = useState(false)
  useEffect(() => {
    const onChange = () => setActive(document.fullscreenElement === ref.current)
    document.addEventListener('fullscreenchange', onChange)
    return () => document.removeEventListener('fullscreenchange', onChange)
  }, [])
  const toggle = useCallback(() => {
    if (document.fullscreenElement) document.exitFullscreen()
    else ref.current?.requestFullscreen?.().catch(() => {})
  }, [])
  return [ref, active, toggle]
}
