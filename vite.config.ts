import react from '@vitejs/plugin-react'
import { defineConfig } from 'vitest/config'

export default defineConfig({
  base: `${(process.env.SITE_BASE ?? '').replace(/\/+$/, '')}/`,
  plugins: [react()],
  build: { target: 'es2023', reportCompressedSize: false, assetsInlineLimit: 0 },
  test: { include: ['tests/**/*.test.ts'] },
})
