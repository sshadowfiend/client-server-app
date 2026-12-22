import { defineStore } from 'pinia'
import { computed, ref } from 'vue'

const WS_URL = import.meta.env.VITE_WS_URL || 'ws://localhost:8000/ws'

export const useWsStore = defineStore('ws', () => {
  const status = ref('connecting')
  const balanceSeq = ref(0)
  const history = ref([])
  const pendingOps = ref(0)

  const balancing = computed(() => pendingOps.value > 0)

  let socket = null
  let reconnectTimer = null
  let heartbeatTimer = null
  let reconnectAttempt = 0
  let hasConnectedBefore = false
  let disposed = false
  const waiters = new Set()
  let balanceListener = null
  let reconnectListener = null

  function setListeners({ onBalance, onReconnect } = {}) {
    if (onBalance) balanceListener = onBalance
    if (onReconnect) reconnectListener = onReconnect
  }

  function startHeartbeat() {
    stopHeartbeat()
    heartbeatTimer = window.setInterval(() => {
      if (socket && socket.readyState === WebSocket.OPEN) {
        try {
          socket.send(JSON.stringify({ type: 'ping' }))
        } catch {
          // Соединение закроется обработчиком onclose
        }
      }
    }, 25000)
  }

  function stopHeartbeat() {
    if (heartbeatTimer) {
      window.clearInterval(heartbeatTimer)
      heartbeatTimer = null
    }
  }

  function scheduleReconnect() {
    if (disposed || reconnectTimer) return
    const delay = Math.min(1000 * 2 ** reconnectAttempt, 10000)
    reconnectAttempt += 1
    status.value = 'reconnecting'
    reconnectTimer = window.setTimeout(() => {
      reconnectTimer = null
      connect()
    }, delay)
  }

  function connect() {
    disposed = false
    if (reconnectTimer) {
      window.clearTimeout(reconnectTimer)
      reconnectTimer = null
    }
    if (socket && (socket.readyState === WebSocket.OPEN || socket.readyState === WebSocket.CONNECTING)) {
      return
    }

    status.value = hasConnectedBefore ? 'reconnecting' : 'connecting'

    try {
      socket = new WebSocket(WS_URL)
    } catch {
      scheduleReconnect()
      return
    }

    socket.onopen = () => {
      reconnectAttempt = 0
      status.value = 'connected'
      startHeartbeat()
      if (hasConnectedBefore) {
        reconnectListener?.()
      }
      hasConnectedBefore = true
    }

    socket.onmessage = (event) => {
      let message
      try {
        message = JSON.parse(event.data)
      } catch {
        return
      }
      if (message && message.event === 'balance') {
        handleBalanceEvent(message)
      }
    }

    socket.onerror = () => {
      // После ошибки браузер сам инициирует onclose
      try {
        socket?.close()
      } catch {
        // ignore
      }
    }

    socket.onclose = () => {
      stopHeartbeat()
      socket = null
      if (disposed) {
        status.value = 'disconnected'
        return
      }
      scheduleReconnect()
    }
  }

  function handleBalanceEvent(message) {
    balanceSeq.value += 1
    const entry = {
      ...message,
      seq: balanceSeq.value,
      receivedAt: Date.now(),
    }

    history.value.push(entry)
    if (history.value.length > 30) {
      history.value.shift()
    }

    for (const waiter of [...waiters]) {
      if (entry.seq > waiter.sinceSeq && waiter.match(entry)) {
        waiters.delete(waiter)
        window.clearTimeout(waiter.timer)
        waiter.resolve(entry)
      }
    }

    balanceListener?.(entry)
  }

  function matchesDeps(event, affectedDeps) {
    const deps = (affectedDeps || []).map((dep) => String(dep).toLowerCase())
    const eventDeps = (event.affected_departments || []).map((dep) => String(dep).toLowerCase())
    return deps.some((dep) => eventDeps.includes(dep))
  }

  function waitForBalance({ affectedDeps = [], sinceSeq, timeout = 20000 } = {}) {
    const startSeq = sinceSeq ?? balanceSeq.value

    const alreadyReceived = history.value.find(
      (event) => event.seq > startSeq && matchesDeps(event, affectedDeps),
    )
    if (alreadyReceived) {
      return Promise.resolve(alreadyReceived)
    }

    return new Promise((resolve) => {
      const waiter = {
        sinceSeq: startSeq,
        match: (event) => matchesDeps(event, affectedDeps),
        resolve,
        timer: null,
      }
      waiter.timer = window.setTimeout(() => {
        waiters.delete(waiter)
        resolve(null)
      }, timeout)
      waiters.add(waiter)
    })
  }

  function startBalancing() {
    pendingOps.value += 1
  }

  function finishBalancing() {
    pendingOps.value = Math.max(0, pendingOps.value - 1)
  }

  function disconnect() {
    disposed = true
    if (reconnectTimer) {
      window.clearTimeout(reconnectTimer)
      reconnectTimer = null
    }
    stopHeartbeat()
    try {
      socket?.close()
    } catch {
      // ignore
    }
    socket = null
    status.value = 'disconnected'
  }

  return {
    status,
    balanceSeq,
    history,
    pendingOps,
    balancing,
    setListeners,
    connect,
    disconnect,
    waitForBalance,
    startBalancing,
    finishBalancing,
  }
})
