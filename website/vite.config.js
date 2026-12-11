import { defineConfig } from 'vite'

export default defineConfig({
  base: './',
  server: {
    port: process.env.FIGMA ? Number(process.env.PORT) : 5173,
    host: process.env.FIGMA ? (process.env.FIGMA_DEV_SERVER_HOST || '0.0.0.0') : undefined,
    strictPort: Boolean(process.env.FIGMA),
  },
  build: {
    rollupOptions: {
      input: {
        main: 'index.html',
        about: 'about.html',
        exploded: 'exploded-view.html',
        warehouse: 'warehouse.html',
        solutions: 'solutions.html',
        solution: 'solution.html',
        sustainability: 'sustainability.html',
        technology: 'technology.html',
        insights: 'insights.html',
        contact: 'contact.html',
        legal: 'legal.html',
        homeV2: 'home-v2.html'
      }
    }
  }
})

