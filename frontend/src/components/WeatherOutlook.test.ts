import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'
import WeatherOutlook from './WeatherOutlook.vue'
import { isWeatherOutlook } from '@/services/responseValidation'
import type { WeatherOutlook as Outlook } from '@/types/api'

const outlook: Outlook = { policy_version: 'weather-outlook-v1', total_days: 7, peaks: [
  { metric: 'precipitation_max_hourly_mm', value: 1.3, unit: 'mm/h', band: 'light', dates: ['2026-12-02'], valid_days: 7, reference: 'wmo-guide8' },
  { metric: 'wind_gust_max_kmh', value: 42.1, unit: 'km/h', band: 'attention', dates: ['2026-12-05', '2026-12-06'], valid_days: 6, reference: 'inmet-guidance' },
] }
describe('destaques datados sem médias', () => {
  it('mantém chuva fraca e datas específicas da maior rajada visíveis', () => {
    const wrapper = mount(WeatherOutlook, { props: { outlook } })
    expect(wrapper.text()).toContain('chuva fraca')
    expect(wrapper.text()).toContain('02/12/2026')
    expect(wrapper.text()).toContain('05/12/2026, 06/12/2026')
    expect(wrapper.text()).toContain('6/7')
    expect(wrapper.findAll('.outlook-peaks > li')).toHaveLength(2)
    wrapper.unmount()
  })
  it('aceita respostas antigas e valida cobertura do novo resumo', () => {
    expect(isWeatherOutlook(undefined)).toBe(true)
    expect(isWeatherOutlook(outlook)).toBe(true)
    expect(isWeatherOutlook({ ...outlook, total_days: 0 })).toBe(false)
    expect(isWeatherOutlook({ ...outlook, peaks: [{ ...outlook.peaks[0], valid_days: 0 }] })).toBe(false)
    const wrapper = mount(WeatherOutlook)
    expect(wrapper.find('section').exists()).toBe(false)
    wrapper.unmount()
  })
})
