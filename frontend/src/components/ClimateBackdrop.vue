<script setup lang="ts">
import { onBeforeUnmount, onMounted, ref } from 'vue'

defineProps<{ resultVisible: boolean }>()

const layer = ref<HTMLDivElement | null>(null)
let frame = 0

function updateScrollPosition() {
  if (frame) return
  frame = window.requestAnimationFrame(() => {
    const scrollPosition = Math.max(0, Math.min(window.scrollY, 360))
    layer.value?.style.setProperty('--scroll-offset', String(scrollPosition * -0.12) + 'px')
    frame = 0
  })
}

onMounted(() => {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
  updateScrollPosition()
  window.addEventListener('scroll', updateScrollPosition, { passive: true })
})

onBeforeUnmount(() => {
  window.removeEventListener('scroll', updateScrollPosition)
  if (frame) window.cancelAnimationFrame(frame)
})
</script>

<template>
  <div
    class="climate-backdrop"
    :class="{ 'climate-backdrop-result': resultVisible }"
    aria-hidden="true"
  >
    <div ref="layer" class="climate-backdrop-layer" />
  </div>
</template>