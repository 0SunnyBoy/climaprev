<script setup lang="ts">
import { computed } from 'vue'
import type { WeatherNotice } from '@/types/api'
import { useLocale } from '@/composables/useLocale'
import { formatDate } from '@/utils/formatters'

const props = withDefaults(defineProps<{ notices?: WeatherNotice[] }>(), { notices: () => [] })
const { locale } = useLocale()
const likely = computed(() => props.notices.some((notice) => notice.likelihood === 'likely'))
const probability = computed(() => {
  const values = props.notices.map((notice) => notice.probability_max_pct)
    .filter((value): value is number => value !== null)
  return values.length ? Math.max(...values) : null
})
</script>

<template>
  <p v-if="notices.length" class="rain-occurrence" role="note">
    <strong>{{ locale === 'en'
      ? (likely ? 'High chance of rain in the period.' : 'Rain is possible in the period.')
      : (likely ? 'Alta probabilidade de chuva no período.' : 'Possibilidade de chuva no período.') }}</strong>
    <span v-if="probability !== null">&nbsp;{{ locale === 'en' ? 'Maximum forecast probability:' : 'Probabilidade máxima prevista:' }} {{ probability }}%.</span>
    <span class="rain-notice-dates">&nbsp;{{ notices.map((notice) => formatDate(notice.date, locale)).join(', ') }}.</span>
    <span>&nbsp;{{ locale === 'en' ? 'See daily amounts below; probability does not measure intensity.' : 'Confira o acumulado por dia nos detalhes; a probabilidade não mede a intensidade.' }}</span>
  </p>
</template>
