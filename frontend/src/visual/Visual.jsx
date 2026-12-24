import { useEffect, useRef } from 'react'
import { drawVisual } from './draw.js'

/** Animated picture of a slide, drawn on a canvas that follows the size of its box. */
export default function Visual({ visual }) {
  const ref = useRef(null)
  useEffect(() => {
    const canvas = ref.current
    const context = canvas.getContext('2d')
    const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches
    let frame
    const started = performance.now()
    const paint = (now) => {
      const { width, height } = canvas.getBoundingClientRect()
      const ratio = window.devicePixelRatio || 1
      if (canvas.width !== Math.round(width * ratio) || canvas.height !== Math.round(height * ratio)) {
        canvas.width = Math.round(width * ratio)
        canvas.height = Math.round(height * ratio)
      }
      // Scenes are laid out for a 560 px wide box and scaled up for the projector.
      const zoom = Math.max(width / 560, 0.6)
      context.setTransform(ratio * zoom, 0, 0, ratio * zoom, 0, 0)
      // Without motion, show a late frame where curves and bars are fully drawn.
      drawVisual(context, width / zoom, height / zoom, still ? 3.3 : (now - started) / 1000, visual)
      if (!still) frame = requestAnimationFrame(paint)
    }
    frame = requestAnimationFrame(paint)
    return () => cancelAnimationFrame(frame)
  }, [visual])
  return (
    <figure className="visual">
      <canvas ref={ref} role="img" aria-label={visual.caption || visual.type} />
      {visual.caption && <figcaption>{visual.caption}</figcaption>}
    </figure>
  )
}
