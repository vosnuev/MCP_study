import { defineConfig, loadEnv } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import path from 'path'

export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, process.cwd(), "")
  const base =
    env.VITE_BASE_PATH || (env.CI_PROJECT_NAME ? `/${env.CI_PROJECT_NAME}/` : "/")

  return {
    plugins: [
      tailwindcss(),
      react()
    ],
    base,
    resolve: {
      alias: {
        "@": path.resolve(__dirname, "./src"),
      },
    },
    test: {
      environment: "jsdom",
      globals: true,
      setupFiles: "./src/test/setup.ts",
    },
  }
})
