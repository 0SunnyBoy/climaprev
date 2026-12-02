import { mount } from '@vue/test-utils'
import { afterEach, describe, expect, it } from 'vitest'
import RainNotice from './RainNotice.vue'
import { useLocale } from '@/composables/useLocale'
import { isWeatherNotice } from '@/services/responseValidation'
import type { WeatherNotice } from '@/types/api'

const notice: WeatherNotice = { date: '2026-12-02', type: 'rain', likelihood: 'likely',
  probability_max_pct: 100, precipitation_sum_mm: 5, precipitation_max_hourly_mm: 1.3,
  basis: ['probability', 'daily_amount'], message: 'Alta probabilidade', policy_version: 'weather-notices-v1' }
afterEach(() => useLocale().setLocale('pt-BR'))
describe('ocorrência de chuva separada de risco', () => {
  it.each(['pt-BR', 'en'] as const)('mostra chuva provável mesmo com 5 mm em %s', (locale) => {
    useLocale().setLocale(locale)
    const wrapper = mount(RainNotice, { props: { notices: [notice] } })
    expect(wrapper.text()).toContain('100%')
    expect(wrapper.text()).toContain(locale === 'en' ? 'High chance' : 'Alta probabilidade')
    expect(wrapper.text()).toContain(locale === 'en' ? 'does not measure intensity' : 'não mede a intensidade')
    wrapper.unmount()
  })
  it('não inventa aviso em respostas antigas sem o campo adicional', () => {
    const wrapper = mount(RainNotice)
    expect(wrapper.find('.rain-occurrence').exists()).toBe(false)
    wrapper.unmount()
  })
  it('preserva ausência de probabilidade sem transformar null em zero', () => {
    const wrapper = mount(RainNotice, { props: { notices: [{ ...notice,
      likelihood: 'possible', probability_max_pct: null }] } })
    expect(wrapper.text()).toContain('Possibilidade')
    expect(wrapper.text()).not.toContain('%')
    wrapper.unmount()
  })
  it('valida o novo aviso e rejeita probabilidade fora dos limites', () => {
    expect(isWeatherNotice(notice)).toBe(true)
    expect(isWeatherNotice({ ...notice, probability_max_pct: 101 })).toBe(false)
    expect(isWeatherNotice({ ...notice, precipitation_sum_mm: -1 })).toBe(false)
    expect(isWeatherNotice({ ...notice, basis: [] })).toBe(false)
  })
})
