import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'
import WeatherConditionIcon from './WeatherConditionIcon.vue'
import type { ForecastDay } from '@/types/api'

describe('ícone contextual', () => {
  it.each([
    [[0, 3, 61, 95], false, 'storm'],
    [[0, 71, 61], false, 'rain'],
    [[0, 71], false, 'snow'],
    [[0, 45], false, 'fog'],
    [[0, 3, 2], false, 'cloud'],
    [[0, 2], false, 'partly-cloudy'],
    [[0], false, 'clear'],
    [[null], false, 'cloud'],
    [[null], true, 'rain'],
  ] as const)('representa códigos %j com fallback %s', (codes, rainRisk, icon) => {
    const days = codes.map((weather_code) => ({ weather_code })) as ForecastDay[]
    const wrapper = mount(WeatherConditionIcon, { props: { days, rainRisk, timezone: 'UTC' } })
    expect(wrapper.get('svg').classes()).toContain(`weather-${icon}`)
    expect(wrapper.get('svg').attributes('aria-label')).toBeTruthy()
    wrapper.unmount()
  })
})
