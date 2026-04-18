import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { resolve } from 'path'
import { fileURLToPath, URL } from 'node:url'

export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url)),
    },
  },
  server: {
    port: 3000,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
        rewrite: (path) => path,
        // 与 creationAxios 超时保持一致
        configure: (proxy) => {
          proxy.on('proxyReq', (_, req) => {
            req.setTimeout(120000)
          })
          proxy.on('error', (err) => {
            console.error('[Vite Proxy] 代理错误:', err.message)
          })
        },
      },
    },
  },
})
