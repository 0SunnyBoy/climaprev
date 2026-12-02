<script setup lang="ts">
import { onBeforeUnmount, onMounted, ref } from 'vue'

// A keyed region only animates when its contents are replaced. Nested regions
// can then resize independently without prolonging the outer animation.
const props = defineProps<{ changeKey?: string }>()
const region = ref<HTMLDivElement | null>(null)
const content = ref<HTMLDivElement | null>(null)
let observer: ResizeObserver | undefined
let animation: Animation | undefined

onMounted(() => {
  const outer = region.value
  const inner = content.value
  if (!outer || !inner || typeof ResizeObserver === 'undefined'
    || typeof outer.animate !== 'function' || typeof window.matchMedia !== 'function') return

  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)')
  let previous = inner.getBoundingClientRect()
  let previousKey = props.changeKey
  observer = new ResizeObserver(() => {
    const next = inner.getBoundingClientRect()
    const canAnimate = previous.width > 0 && Math.abs(previous.width - next.width) < 1
      && Math.abs(previous.height - next.height) >= 1 && !reducedMotion.matches
      && (props.changeKey === undefined || props.changeKey !== previousKey)
    const start = animation ? outer.getBoundingClientRect().height : previous.height
    previous = next
    previousKey = props.changeKey
    if (!canAnimate) return

    animation?.cancel()
    const resize = outer.animate([
      { height: start + 'px', overflow: 'clip' },
      { height: next.height + 'px', overflow: 'clip' },
    ], { duration: 240, easing: 'cubic-bezier(.22, 1, .36, 1)' })
    animation = resize
    resize.onfinish = () => {
      if (animation === resize) animation = undefined
    }
  })
  observer.observe(inner)
})

onBeforeUnmount(() => {
  observer?.disconnect()
  animation?.cancel()
})
</script>

<template>
  <div ref="region" class="motion-region">
    <div ref="content" class="motion-region-content"><slot /></div>
  </div>
</template>

<style scoped>
.motion-region { overflow-clip-margin: 8px; }
.motion-region-content { display: flow-root; }
</style>
