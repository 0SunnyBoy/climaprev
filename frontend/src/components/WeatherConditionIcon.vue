<script setup lang="ts">
import { computed } from 'vue'
import type { ForecastDay } from '@/types/api'
import { useLocale } from '@/composables/useLocale'

const props = defineProps<{ days: ForecastDay[]; timezone: string; rainRisk: boolean }>()
const { t } = useLocale()
const groups = [
  { icon: 'storm', codes: [95, 96, 99] },
  { icon: 'rain', codes: [51, 53, 55, 56, 57, 61, 63, 65, 66, 67, 80, 81, 82] },
  { icon: 'snow', codes: [71, 73, 75, 77, 85, 86] },
  { icon: 'fog', codes: [45, 48] },
  { icon: 'cloud', codes: [3] },
  { icon: 'partly-cloudy', codes: [1, 2] },
] as const
const weatherIcon = computed(() => {
  const codes = props.days.flatMap((day) => day.weather_code === null ? [] : [day.weather_code])
  const group = groups.find((group) => codes.some((code) => group.codes.some((item) => item === code)))
  return group?.icon ?? (props.rainRisk ? 'rain' : codes.includes(0) ? 'clear' : 'cloud')
})
const isNight = computed(() => {
  let hour: number
  try {
    hour = Number(new Intl.DateTimeFormat('en-GB', {
      timeZone: props.timezone, hour: '2-digit', hourCycle: 'h23',
    }).format(new Date()))
  } catch {
    hour = new Date().getUTCHours()
  }
  return hour < 6 || hour >= 18
})
</script>

<template>
  <svg class="weather-condition-icon" :class="['weather-' + weatherIcon, { 'weather-night': isNight }]" viewBox="0 0 88 72" role="img" :aria-label="t('weatherConditionIcon')">
    <circle v-if="weatherIcon === 'clear' && !isNight" cx="44" cy="32" r="17" class="weather-sun" />
    <path v-if="isNight" d="M53 13a23 23 0 1 0 22 39A21 21 0 0 1 53 13Z" class="weather-moon" />
    <circle v-if="weatherIcon === 'partly-cloudy' && !isNight" cx="35" cy="25" r="12" class="weather-sun" />
    <path v-if="['partly-cloudy','cloud','rain','storm','snow','fog'].includes(weatherIcon)" d="M22 49a13 13 0 0 1 1-26 18 18 0 0 1 34 4 11 11 0 0 1 3 22Z" class="weather-cloud-shape" />
    <g v-if="weatherIcon==='rain'||weatherIcon==='storm'" class="weather-rain-lines"><path d="m29 54-4 9m17-9-4 9m17-9-4 9" /></g>
    <path v-if="weatherIcon==='storm'" d="m47 48-10 15h9l-3 10 13-17h-9l4-8Z" class="weather-lightning" />
    <g v-if="weatherIcon==='snow'" class="weather-snow-dots"><circle cx="29" cy="60" r="2" /><circle cx="45" cy="63" r="2" /><circle cx="58" cy="58" r="2" /></g>
    <g v-if="weatherIcon==='fog'" class="weather-rain-lines"><path d="M25 57h38M20 64h38" /></g>
  </svg>
</template>
