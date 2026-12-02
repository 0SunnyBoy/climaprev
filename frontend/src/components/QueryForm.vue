<script setup lang="ts">
import MotionRegion from '@/components/MotionRegion.vue'
import { computed, nextTick, onBeforeUnmount, onMounted, reactive, ref } from 'vue'
import LocationAutocomplete from '@/components/LocationAutocomplete.vue'
import { useLocale } from '@/composables/useLocale'
import { emptyQueryForm, type QueryFormState } from '@/types/query'
import type { LocationCandidate } from '@/types/api'
import { apiUrl } from '@/config/api'
import { forecastWindow } from '@/utils/forecastWindow'

defineProps<{
  loading: boolean
  cooldownSeconds: number
}>()

const emit = defineEmits<{
  submit: [state: QueryFormState]
  cancel: []
  invalid: []
  selected: [candidate: LocationCandidate]
}>()

const { t } = useLocale()

const formRef = ref<HTMLFormElement | null>(null)
const locationRef = ref<{ focus: () => void } | null>(null)
const form = reactive(emptyQueryForm())
const errorSources = reactive<Record<string, string | (() => string)>>({})
const fieldErrors = computed(() => Object.fromEntries(Object.entries(errorSources)
  .map(([name, message]) => [name, typeof message === 'function' ? message() : message])))
const windowDates = ref(forecastWindow())
const maxEndDate = computed(() => {
  if (!form.startDate) return windowDates.value.last
  const end = new Date(`${form.startDate}T00:00:00Z`)
  if (!Number.isFinite(end.getTime())) return windowDates.value.last
  end.setUTCDate(end.getUTCDate() + 6)
  const limit = end.toISOString().slice(0, 10)
  return limit < windowDates.value.last ? limit : windowDates.value.last
})
let clockTimer: ReturnType<typeof setInterval> | undefined
function refreshWindow() { windowDates.value = forecastWindow() }
onMounted(() => {
  clockTimer = setInterval(refreshWindow, 30_000)
  window.addEventListener('focus', refreshWindow)
  document.addEventListener('visibilitychange', refreshWindow)
})
onBeforeUnmount(() => {
  clearInterval(clockTimer)
  window.removeEventListener('focus', refreshWindow)
  document.removeEventListener('visibilitychange', refreshWindow)
})

function clearValidity(event: Event) {
  const target = event.target
  if (target instanceof HTMLInputElement || target instanceof HTMLSelectElement) {
    target.setCustomValidity('')
    delete errorSources[target.name]
  }
}

function onInvalidField(event: Event) {
  const target = event.target
  if (!(target instanceof HTMLInputElement || target instanceof HTMLSelectElement)) return
  errorSources[target.name] = target.validationMessage
  emit('invalid')
}

function submit() {
  refreshWindow()
  Object.keys(errorSources).forEach((name) => delete errorSources[name])
  const start = formRef.value?.elements.namedItem('start_date') as HTMLInputElement | null
  if (start) {
    start.setCustomValidity('')
    if (form.startDate && (form.startDate < windowDates.value.first || form.startDate > windowDates.value.last)) {
      start.setCustomValidity(t('invalidPeriod'))
    }
  }
  const end = formRef.value?.elements.namedItem('end_date') as HTMLInputElement | null
  if (end) {
    end.setCustomValidity('')
    if (form.endDate && (form.endDate < form.startDate || form.endDate > maxEndDate.value)) {
      end.setCustomValidity(t('invalidPeriod'))
    }
  }
  if (!formRef.value?.reportValidity()) {
    emit('invalid')
    return
  }
  emit('submit', { ...form })
}

function closePicker(event: Event) {
  const picker = event.currentTarget instanceof Element ? event.currentTarget.closest('details') : null
  if (picker?.open) {
    picker.open = false
    picker.querySelector('summary')?.focus()
  }
}

function selectTemperature(unit: QueryFormState['temperatureUnit'], event: MouseEvent) {
  form.temperatureUnit = unit
  delete errorSources.temperature_unit
  closePicker(event)
}

function onPickerFocusOut(event: FocusEvent) {
  const picker = event.currentTarget
  if (picker instanceof HTMLDetailsElement && !picker.contains(event.relatedTarget as Node | null)) picker.open = false
}

function focusField(name: string) {
  if (name === 'temperature_unit') {
    document.getElementById(name)?.focus()
    return
  }
  if (name === 'location_text') locationRef.value?.focus()
  else (formRef.value?.elements.namedItem(name) as HTMLElement | null)?.focus()
}

function setFieldError(name: string, message: string | (() => string)) {
  errorSources[name] = message
  nextTick(() => focusField(name))
}

defineExpose({ setFieldError })
</script>

<template>
  <form
    id="query-form"
    ref="formRef"
    autocomplete="off"
    :action="apiUrl('/api/v1/risk')"
    method="post"
    :aria-busy="loading"
    @submit.prevent="submit"
    @input="clearValidity"
    @change="clearValidity"
    @invalid.capture="onInvalidField"
  >
    <MotionRegion>
      <div class="location-row">
        <div class="field mode-field">
          <span id="location-mode-label">{{ t('searchBy') }}</span>
          <details class="form-picker" @keydown.esc.stop="closePicker" @focusout="onPickerFocusOut">
            <summary id="location-mode" aria-labelledby="location-mode-label location-mode-value">
              <span id="location-mode-value">{{ form.locationMode === 'city' ? t('city') : t('coordinates') }}</span>
              <span class="form-picker-chevron" aria-hidden="true"></span>
            </summary>
            <div class="form-picker-options" role="group" aria-labelledby="location-mode-label">
              <button type="button" :aria-pressed="form.locationMode === 'city'" @click="form.locationMode = 'city'; closePicker($event)">{{ t('city') }}</button>
              <button id="location-mode-coordinates" type="button" :aria-pressed="form.locationMode === 'coordinates'" @click="form.locationMode = 'coordinates'; closePicker($event)">{{ t('coordinates') }}</button>
            </div>
          </details>
        </div>
        <div id="city-fields" class="field city-field" :hidden="form.locationMode === 'coordinates'">
          <LocationAutocomplete
            ref="locationRef"
            v-model="form.locationText"
            :disabled="form.locationMode === 'coordinates'"
            :required="form.locationMode === 'city'"
            :error="fieldErrors.location_text"
            @selected="emit('selected', $event)"
          />
        </div>
        <fieldset id="coordinate-fields" class="coordinates" :hidden="form.locationMode !== 'coordinates'" :disabled="form.locationMode !== 'coordinates'">
          <legend>{{ t('coordinatesLegend') }}</legend>
          <div class="field">
            <label for="latitude">{{ t('latitude') }}</label>
            <input id="latitude" v-model="form.latitude" name="latitude" type="number" min="-90" max="90" step="any" placeholder="-1.4558" :aria-invalid="Boolean(fieldErrors.latitude)" :aria-describedby="fieldErrors.latitude ? 'latitude-error' : undefined" required />
            <span v-if="fieldErrors.latitude" id="latitude-error" class="field-error">{{ fieldErrors.latitude }}</span>
          </div>
          <div class="field">
            <label for="longitude">{{ t('longitude') }}</label>
            <input id="longitude" v-model="form.longitude" name="longitude" type="number" min="-180" max="180" step="any" placeholder="-48.4902" :aria-invalid="Boolean(fieldErrors.longitude)" :aria-describedby="fieldErrors.longitude ? 'longitude-error' : undefined" required />
            <span v-if="fieldErrors.longitude" id="longitude-error" class="field-error">{{ fieldErrors.longitude }}</span>
          </div>
        </fieldset>
      </div>
    </MotionRegion>
    <MotionRegion>
      <div class="period-row">
        <div class="field">
          <label for="start_date">{{ t('startDate') }}</label>
          <input id="start_date" v-model="form.startDate" name="start_date" type="date" :min="windowDates.first" :max="windowDates.last" :aria-invalid="Boolean(fieldErrors.start_date)" :aria-describedby="fieldErrors.start_date ? 'window-hint horizon-hint start-date-error' : 'window-hint horizon-hint'" required />
          <span id="window-hint" class="field-hint">{{ t('forecastWindowHint') }} {{ windowDates.first }} – {{ windowDates.last }}.</span>
          <span id="horizon-hint" class="field-hint">{{ t('forecastHorizonNote') }}</span>
          <span v-if="fieldErrors.start_date" id="start-date-error" class="field-error">{{ fieldErrors.start_date }}</span>
        </div>
        <div class="field">
          <label for="end_date">{{ t('endDate') }} <span class="optional">{{ t('optional') }}</span></label>
          <input id="end_date" v-model="form.endDate" name="end_date" type="date" :min="form.startDate || windowDates.first" :max="maxEndDate" :aria-invalid="Boolean(fieldErrors.end_date)" :aria-describedby="fieldErrors.end_date ? 'end-hint end-date-error' : 'end-hint'" />
          <span id="end-hint" class="field-hint">{{ t('endDateHint') }}</span>
          <span v-if="fieldErrors.end_date" id="end-date-error" class="field-error">{{ fieldErrors.end_date }}</span>
        </div>
        <div class="field">
          <label id="temperature-label">{{ t('temperature') }}</label>
          <details class="form-picker" @keydown.esc.stop="closePicker" @focusout="onPickerFocusOut">
            <summary id="temperature_unit" aria-labelledby="temperature-label temperature-value" :aria-invalid="Boolean(fieldErrors.temperature_unit)" :aria-describedby="fieldErrors.temperature_unit ? 'temperature-unit-error' : undefined">
              <span id="temperature-value">{{ form.temperatureUnit === 'celsius' ? t('celsius') : t('fahrenheit') }}</span>
              <span class="form-picker-chevron" aria-hidden="true"></span>
            </summary>
            <div class="form-picker-options" role="group" aria-labelledby="temperature-label">
              <button type="button" :aria-pressed="form.temperatureUnit === 'celsius'" @click="selectTemperature('celsius', $event)">{{ t('celsius') }}</button>
              <button type="button" :aria-pressed="form.temperatureUnit === 'fahrenheit'" @click="selectTemperature('fahrenheit', $event)">{{ t('fahrenheit') }}</button>
            </div>
          </details>
          <span v-if="fieldErrors.temperature_unit" id="temperature-unit-error" class="field-error">{{ fieldErrors.temperature_unit }}</span>
        </div>
        <div class="form-actions">
          <button class="primary" type="submit" :disabled="cooldownSeconds > 0">
            {{ t(loading ? 'submitQueryLoading' : 'submitQuery') }} <span aria-hidden="true">↗</span>
          </button>
          <button v-if="loading" id="cancel-query" class="secondary" type="button" @click="emit('cancel')">{{ t('cancel') }}</button>
        </div>
      </div>
    </MotionRegion>
  </form>
</template>
