<script setup lang="ts">
import { computed } from 'vue'
import { weatherReferences } from '@/config/weatherReferences'
import type { MeasurementPeak, WeatherOutlook } from '@/types/api'
import { useLocale } from '@/composables/useLocale'
import { formatDate, formatValue, temperatureUnit } from '@/utils/formatters'

const props = defineProps<{ outlook?: WeatherOutlook | null }>()
const { locale } = useLocale()
const primary = computed(() => props.outlook?.peaks.filter((peak) =>
  ['precipitation_max_hourly_mm', 'wind_gust_max_kmh'].includes(peak.metric)) ?? [])
const other = computed(() => props.outlook?.peaks.filter((peak) =>
  !['precipitation_max_hourly_mm', 'wind_gust_max_kmh'].includes(peak.metric)) ?? [])
function label(peak: MeasurementPeak) {
  const en = locale.value === 'en'
  const metrics: Record<string, string> = {
    precipitation_max_hourly_mm: en ? 'Peak hourly precipitation' : 'Pico horário de precipitação',
    precipitation_sum_mm: en ? 'Largest daily total' : 'Maior acumulado diário',
    wind_gust_max_kmh: en ? 'Peak wind gust' : 'Maior rajada de vento',
    wind_max_kmh: en ? 'Maximum wind' : 'Vento máximo',
    temperature_max: en ? 'Highest temperature' : 'Maior temperatura',
    temperature_min: en ? 'Lowest temperature' : 'Menor temperatura',
    humidity_mean_pct: en ? 'Lowest daily mean humidity' : 'Menor umidade média diária',
  }
  return metrics[peak.metric] ?? peak.metric
}
function band(peak: MeasurementPeak) {
  const pt: Record<string, string> = { none: 'sem acumulado horário previsto', light: 'chuva fraca',
    moderate: 'chuva moderada', strong: 'chuva forte', very_strong: 'chuva muito forte',
    below_attention: 'abaixo da referência de atenção', attention: 'atenção',
    danger: 'atenção elevada', extreme: 'atenção muito elevada', descriptive: 'valor descritivo' }
  const en: Record<string, string> = { none: 'no hourly amount forecast', light: 'light rain',
    moderate: 'moderate rain', strong: 'heavy rain', very_strong: 'very heavy rain',
    below_attention: 'below the attention reference', attention: 'attention',
    danger: 'elevated attention', extreme: 'very elevated attention', descriptive: 'descriptive value' }
  return (locale.value === 'en' ? en : pt)[peak.band] ?? peak.band
}
function amount(peak: MeasurementPeak) {
  const unit = (peak.unit === 'celsius' || peak.unit === 'fahrenheit') ? temperatureUnit(peak.unit)
    : peak.unit === 'mm/day' ? (locale.value === 'en' ? 'mm/day' : 'mm/dia') : peak.unit
  return formatValue(peak.value, unit, locale.value)
}
function dates(peak: MeasurementPeak) {
  return peak.dates.map((day) => formatDate(day, locale.value)).join(', ')
}
</script>

<template>
  <section v-if="outlook?.peaks.length" class="weather-outlook" :aria-label="locale === 'en' ? 'Dated highlights' : 'Destaques com data'">
    <h3>{{ locale === 'en' ? 'Highlights of the period' : 'Destaques do período' }}</h3>
    <p class="outlook-hint">{{ locale === 'en' ? 'Highest forecast values and their dates.' : 'Maiores valores previstos e dias de ocorrência.' }}</p>
    <ul class="outlook-peaks">
      <li v-for="peak in primary" :key="peak.metric" :data-band="peak.band">
        <strong>{{ label(peak) }} · {{ amount(peak) }}</strong>
        <span>{{ band(peak) }} · {{ dates(peak) }}</span>
        <small v-if="peak.valid_days < outlook.total_days">{{ locale === 'en' ? 'Available days:' : 'Dias disponíveis:' }} {{ peak.valid_days }}/{{ outlook.total_days }}</small>
      </li>
    </ul>
    <details class="outlook-other">
      <summary>{{ locale === 'en' ? 'Other measurements and references' : 'Outras medições e referências' }}</summary>
      <ul class="outlook-peaks">
        <li v-for="peak in other" :key="peak.metric">
          <strong>{{ label(peak) }} · {{ amount(peak) }}</strong>
          <span>{{ dates(peak) }} · {{ peak.valid_days }}/{{ outlook.total_days }} {{ locale === 'en' ? 'available days' : 'dias disponíveis' }}</span>
        </li>
      </ul>
      <p class="outlook-hint">{{ locale === 'en' ? 'Rain intensity: WMO-No.8 (2008) reference, approximated with hourly forecast amounts. Gust attention: local adaptation of INMET criteria. These are not official warnings or calibrated local impact predictions. Temperature and mean humidity are descriptive.' : 'Intensidade da chuva: referência OMM n.8 (2008), aproximada com acumulados horários previstos. Atenção às rajadas: adaptação local de critérios INMET. Não são alertas oficiais nem previsão calibrada de impacto local. Temperatura e umidade média são descritivas.' }}</p>
      <p class="outlook-hint"><template v-for="(reference, index) in weatherReferences" :key="reference.href"><span v-if="index"> · </span><a :href="reference.href" target="_blank" rel="noopener noreferrer">{{ reference.label }}</a></template></p>
    </details>
  </section>
</template>
