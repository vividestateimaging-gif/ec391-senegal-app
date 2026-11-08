import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  build: {
    // Plotly ships as one large pre-minified file. The app loads it on demand
    // in its own chunk, so the size warning for that chunk is expected.
    chunkSizeWarningLimit: 5000,
  },
})
