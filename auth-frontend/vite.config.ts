import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { defineConfig as defineVitestConfig, mergeConfig } from 'vitest/config'

export default mergeConfig(
  defineConfig({
    plugins: [react()],
  }),
  defineVitestConfig({
    test: {
      globals: true,      // THIS IS THE FIX
      environment: 'jsdom',
      setupFiles: './src/setupTests.ts',
    },
  })
)
