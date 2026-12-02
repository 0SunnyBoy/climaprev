import { computed, onBeforeUnmount, onMounted, ref } from 'vue'

export type Theme = 'light' | 'dark'

const STORAGE_KEY = 'climaprev-theme'

function readStoredTheme(): Theme | null {
  if (typeof window === 'undefined') return null
  try {
    const stored = window.localStorage.getItem(STORAGE_KEY)
    return stored === 'light' || stored === 'dark' ? stored : null
  } catch {
    return null
  }
}

function systemTheme(): Theme {
  return typeof window !== 'undefined'
    && typeof window.matchMedia === 'function'
    && window.matchMedia('(prefers-color-scheme: dark)').matches
    ? 'dark'
    : 'light'
}

function applyTheme(theme: Theme) {
  if (typeof document === 'undefined') return
  document.documentElement.dataset.theme = theme
}

function currentPeriod() {
  const hour = new Date().getHours()
  if (hour < 6 || hour >= 19) return 'night'
  return hour < 17 ? 'day' : 'sunset'
}

export function useTheme() {
  const theme = ref<Theme>(readStoredTheme() ?? systemTheme())
  let mediaQuery: MediaQueryList | undefined
  let transitionTimer: ReturnType<typeof setTimeout> | undefined

  let periodTimer: ReturnType<typeof setInterval> | undefined
  let transitionFrame: number | undefined

  applyTheme(theme.value)
  if (typeof document !== 'undefined') document.documentElement.dataset.dayPeriod = currentPeriod()

  function animatePalette(update: () => void) {
    const root = document.documentElement
    root.classList.add('theme-transition')
    if (transitionFrame !== undefined) window.cancelAnimationFrame(transitionFrame)
    transitionFrame = window.requestAnimationFrame(() => {
      transitionFrame = undefined
      update()
      root.dataset.theme = theme.value
      if (transitionTimer) clearTimeout(transitionTimer)
      transitionTimer = setTimeout(() => {
        root.classList.remove('theme-transition')
        transitionTimer = undefined
      }, 700)
    })
  }

  function syncDayPeriod() {
    document.documentElement.dataset.dayPeriod = currentPeriod()
  }

  function syncPeriod() {
    if (document.documentElement.dataset.dayPeriod !== currentPeriod()) {
      animatePalette(syncDayPeriod)
    }
  }

  function setTheme(nextTheme: Theme, persist = true, animate = false) {
    theme.value = nextTheme
    if (animate && typeof document !== 'undefined' && typeof window !== 'undefined') {
      animatePalette(syncDayPeriod)
    } else {
      applyTheme(nextTheme)
    }
    if (!persist || typeof window === 'undefined') return
    try {
      window.localStorage.setItem(STORAGE_KEY, nextTheme)
    } catch {
      // A blocked storage should not prevent the theme from changing.
    }
  }

  function toggleTheme() {
    setTheme(theme.value === 'dark' ? 'light' : 'dark', true, true)
  }

  function followSystemTheme(event: MediaQueryListEvent) {
    if (!readStoredTheme()) setTheme(event.matches ? 'dark' : 'light', false)
  }

  onMounted(() => {
    periodTimer = setInterval(syncPeriod, 15_000)
    document.addEventListener('visibilitychange', syncPeriod)
    window.addEventListener('focus', syncPeriod)
    if (typeof window.matchMedia !== 'function') return
    mediaQuery = window.matchMedia('(prefers-color-scheme: dark)')
    mediaQuery.addEventListener('change', followSystemTheme)
  })

  onBeforeUnmount(() => {
    clearInterval(periodTimer)
    document.removeEventListener('visibilitychange', syncPeriod)
    window.removeEventListener('focus', syncPeriod)
    if (transitionFrame !== undefined) window.cancelAnimationFrame(transitionFrame)
    document.documentElement.classList.remove('theme-transition')
    mediaQuery?.removeEventListener('change', followSystemTheme)
    if (transitionTimer) clearTimeout(transitionTimer)
  })

  return {
    theme,
    isDark: computed(() => theme.value === 'dark'),
    toggleTheme,
  }
}
