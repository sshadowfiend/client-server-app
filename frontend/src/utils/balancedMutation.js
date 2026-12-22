import { useDataStore } from '../stores/data'
import { useToastsStore } from '../stores/toasts'
import { useWsStore } from '../stores/ws'

/**
 * Выполняет мутацию, требующую балансировки:
 * 1) сразу применяет ответ API к текущему состоянию;
 * 2) ждёт WS-событие balance для затронутых кафедр;
 * 3) после завершения балансировки дожидается обновлённых данных.
 */
export async function runBalancedMutation({
  request,
  applyResponse,
  onApplied,
  affectedDeps,
  successMessage,
  timeout = 20000,
}) {
  const ws = useWsStore()
  const data = useDataStore()
  const toasts = useToastsStore()

  const sinceSeq = ws.balanceSeq
  ws.startBalancing()

  try {
    const response = await request()

    if (applyResponse) {
      applyResponse(response)
    }
    if (successMessage) {
      toasts.success(successMessage)
    }
    if (onApplied) {
      onApplied(response)
    }

    const event = await ws.waitForBalance({
      affectedDeps,
      sinceSeq,
      timeout,
    })

    if (!event) {
      toasts.warning('Событие балансировки не получено вовремя. Данные обновлены вручную.')
      await data.reloadAll({ silent: true }).catch(() => {
        toasts.error(data.error || 'Не удалось обновить данные после балансировки')
      })
      return { response, balanceEvent: null }
    }

    if (event.status === 'completed') {
      // Глобальный обработчик WS уже запустил перезагрузку данных
      await data.waitForIdle()
      if (data.error) {
        toasts.error(data.error)
      }
    } else {
      toasts.error(
        `Балансировка не завершена${event.error_message ? `: ${event.error_message}` : ''}`,
      )
      await data.reloadAll({ silent: true }).catch(() => {})
    }

    return { response, balanceEvent: event }
  } catch (err) {
    if (err?.name !== 'ApiError') {
      console.error(err)
    }
    throw err
  } finally {
    ws.finishBalancing()
  }
}
