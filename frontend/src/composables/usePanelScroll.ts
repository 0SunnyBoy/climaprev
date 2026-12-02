import { onBeforeUnmount, onMounted } from 'vue'

/** One cancellable animation per panel; user scrolling always takes priority. */
export function usePanelScroll() {
  let frame = 0

  function cancel() {
    window.cancelAnimationFrame(frame)
    frame = 0
  }

  function scrollTo(target: number, duration: number) {
    cancel()
    const start = window.scrollY
    const reducedMotion = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
    if (reducedMotion || duration <= 0) {
      window.scrollTo({ top: target, behavior: 'instant' })
      return
    }
    if (Math.abs(target - start) < 1) return
    const began = performance.now()
    function advance(now: number) {
      const progress = Math.min(1, Math.max(0, (now - began) / duration))
      const eased = 1 - Math.pow(1 - progress, 3)
      window.scrollTo({ top: start + (target - start) * eased, behavior: 'instant' })
      frame = progress < 1 ? window.requestAnimationFrame(advance) : 0
    }
    frame = window.requestAnimationFrame(advance)
  }

  onMounted(() => {
    window.addEventListener('wheel', cancel, { passive: true })
    window.addEventListener('touchmove', cancel, { passive: true })
  })
  onBeforeUnmount(() => {
    cancel()
    window.removeEventListener('wheel', cancel)
    window.removeEventListener('touchmove', cancel)
  })
  return { scrollTo, cancel }
}
