<script setup lang="ts">
import { computed, ref } from 'vue'
import WeatherConditionIcon from './WeatherConditionIcon.vue'
import { usePanelScroll } from '@/composables/usePanelScroll'
import type { ForecastDay } from '@/types/api'
import { useLocale } from '@/composables/useLocale'
import type { ForecastRisk, DataCompleteness, RiskOverview } from '@/types/api'
import { formatDate, formatValue, temperatureUnit } from '@/utils/formatters'

const props = withDefaults(defineProps<{
  risk: ForecastRisk
  overview: RiskOverview
  completeness: DataCompleteness
  days?: ForecastDay[]
  timezone?: string
}>(), { days: () => [], timezone: 'UTC' })

const { locale, t } = useLocale()
const detailsExpanded = ref(false)
const { scrollTo, cancel } = usePanelScroll()
let scrollBeforeOpening = 0
const rainRisk = computed(() => props.risk.conditions.some((condition) =>
  ['heavy_rain_proxy', 'flooding_risk_proxy'].includes(condition.type)))

function toggleOptionalDetails(event: MouseEvent) {
  cancel()
  const opening = !detailsExpanded.value
  detailsExpanded.value = opening
  const trigger = event.currentTarget
  if (!(trigger instanceof HTMLButtonElement)
    || window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) return
  const start = window.scrollY
  if (opening) scrollBeforeOpening = start
  const target = opening ? Math.max(start, start + trigger.getBoundingClientRect().top - 24)
    : Math.min(start, scrollBeforeOpening)
  scrollTo(target, 360)
}

function riskLabel(level: string): string {
  return level === 'low' ? t('riskLow') : level === 'moderate' ? t('riskModerate') : t('riskHigh')
}

function conditionLabel(type: string): string {
  const labels: Record<string, string> = {
    heavy_rain_proxy: t('conditionHeavyRain'),
    flooding_risk_proxy: t('conditionFlooding'),
    strong_wind_proxy: t('conditionStrongWind'),
    temperature_extreme_proxy: t('conditionExtremeTemperature'),
  }
  return labels[type] || type
}

function conditionUnit(unit: string): string {
  if (unit === 'celsius' || unit === 'fahrenheit') return temperatureUnit(unit)
  return unit === 'mm/day' ? (locale.value === 'en' ? 'mm/day' : 'mm/dia') : unit
}

function conditionReason(conditionType: string, original: string): string {
  if (locale.value !== 'en') return original
  if (conditionType === 'flooding_risk_proxy') return t('reasonFlooding')
  if (conditionType === 'heavy_rain_proxy') return t('reasonHeavyRain')
  if (conditionType === 'strong_wind_proxy') return t('reasonStrongWind')
  if (conditionType === 'temperature_extreme_proxy') return t('reasonExtremeTemperature')
  return original
}

const datedConditions = computed(() => props.risk.conditions.map((condition) => ({
  ...condition,
  dates: props.risk.daily.filter((day) => day.conditions.some((item) =>
    item.type === condition.type && item.severity === condition.severity
      && item.value === condition.value && item.unit === condition.unit))
    .map((day) => formatDate(day.date, locale.value)).join(', '),
})))

function peakDays(overview: RiskOverview): string {
  return overview.peak_days.map((day) => formatDate(day, locale.value)).join(', ')
}
</script>

<template>
  <section class="risk-section">
    <div class="risk-title">
      <h3>{{ t('riskEstimate') }}</h3>
      <p>{{ t('wholePeriod') }}</p>
    </div>
    <div class="risk-assessment">
      <div class="risk-assessment-copy">
        <p v-if="completeness === 'unavailable'" class="quality-warning">{{ t('insufficientData') }}</p>
        <p v-else class="risk-level" :class="'risk-' + overview.level">{{ riskLabel(overview.level) }}</p>
      </div>
      <WeatherConditionIcon v-if="completeness !== 'unavailable'" :days="days" :timezone="timezone" :rain-risk="rainRisk" />
    </div>
    <div class="risk-notices">
      <p v-if="overview.source === 'official_alert'" class="official-priority">{{ t('officialRiskPriority') }}</p>
      <p v-if="completeness === 'partial'" class="quality-warning">{{ t('incompleteData') }}</p>
      <p class="risk-explanation">{{ t('riskExplanation') }}</p>
    </div>
  </section>
  <button type="button" class="optional-result-summary" :aria-expanded="detailsExpanded" aria-controls="optional-result-content" @click="toggleOptionalDetails">
    <span>{{ t('optionalForecastDetails') }}</span>
    <span class="optional-result-chevron" :class="{ 'is-expanded': detailsExpanded }" aria-hidden="true"></span>
  </button>
  <div id="optional-result-content" class="optional-result-expansion" :class="{ 'optional-result-expanded': detailsExpanded }" :inert="!detailsExpanded">
    <div class="optional-result-body">
      <p v-if="completeness === 'complete'" class="quality-line">{{ t('completeData') }}</p>
      <div v-if="overview.peak_days.length" class="peak-risk" role="note">
        <div class="peak-risk-heading">
          <strong>{{ t('peakRiskTitle') }}</strong>
          <span>{{ peakDays(overview) }}</span>
        </div>
        <p>{{ t('peakRiskBody') }}</p>
      </div>
      <ul v-if="completeness !== 'unavailable' && risk.conditions.length" class="conditions">
        <li v-for="condition in datedConditions" :key="condition.type + '-' + condition.value + '-' + condition.reason">
          <strong>{{ conditionLabel(condition.type) }} · {{ formatValue(condition.value, conditionUnit(condition.unit), locale) }}</strong>
          <p class="condition-date">{{ locale === 'en' ? 'Attention level:' : 'Nível de atenção:' }} {{ condition.severity === 'high' ? (locale === 'en' ? 'high' : 'elevado') : (locale === 'en' ? 'moderate' : 'moderado') }}<span v-if="condition.dates"> · {{ condition.dates }}</span></p>
          <p class="condition-reason">{{ conditionReason(condition.type, condition.reason) }}</p>
        </li>
      </ul>
      <slot name="details"></slot>
    </div>
  </div>
</template>
