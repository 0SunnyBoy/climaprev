import { mount } from '@vue/test-utils'
import { defineComponent } from 'vue'
import { afterEach, describe, expect, it, vi } from 'vitest'
import { usePanelScroll } from './usePanelScroll'

afterEach(() => { vi.restoreAllMocks(); vi.unstubAllGlobals() })

describe('rolagem dos painéis', () => {
  function panel(reducedMotion = false) {
    vi.stubGlobal('matchMedia', vi.fn(() => ({ matches: reducedMotion })))
    const callbacks = new Map<number, FrameRequestCallback>()
    let identifier = 0
    vi.stubGlobal('requestAnimationFrame', vi.fn((callback: FrameRequestCallback) => {
      callbacks.set(++identifier, callback)
      return identifier
    }))
    const cancel = vi.fn((id: number) => {
      callbacks.delete(id)
    })
    vi.stubGlobal('cancelAnimationFrame', cancel)
    const scroll = vi.spyOn(window, 'scrollTo').mockImplementation(() => {})
    vi.spyOn(performance, 'now').mockReturnValue(0)
    let controller!: ReturnType<typeof usePanelScroll>
    const wrapper = mount(defineComponent({
      setup() { controller = usePanelScroll(); return () => null },
    }))
    return { wrapper, controller, callbacks, cancel, scroll }
  }

  it('termina no destino e cancela uma animação substituída', () => {
    const p = panel()
    p.controller.scrollTo(100, 360)
    p.controller.scrollTo(200, 360)
    expect(p.callbacks.has(1)).toBe(false)
    p.callbacks.get(2)!(360)
    expect(p.scroll).toHaveBeenLastCalledWith({ top: 200, behavior: 'instant' })
    p.wrapper.unmount()
  })

  it.each(['wheel', 'touchmove'])('respeita a intervenção %s e limpa ao desmontar', (event) => {
    const p = panel()
    p.controller.scrollTo(100, 360)
    window.dispatchEvent(new Event(event))
    expect(p.callbacks.size).toBe(0)
    p.controller.scrollTo(200, 360)
    p.wrapper.unmount()
    expect(p.callbacks.size).toBe(0)
    const calls = p.cancel.mock.calls.length
    window.dispatchEvent(new Event(event))
    expect(p.cancel).toHaveBeenCalledTimes(calls)
  })

  it('usa posição instantânea quando o usuário reduz movimentos', () => {
    const p = panel(true)
    p.controller.scrollTo(100, 420)
    expect(p.callbacks.size).toBe(0)
    expect(p.scroll).toHaveBeenCalledWith({ top: 100, behavior: 'instant' })
    p.wrapper.unmount()
  })
})
