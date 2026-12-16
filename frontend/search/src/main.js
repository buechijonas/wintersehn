import '@fontsource/manrope/700.css'
import './assets/main.css'
import '@core/lib/theme.js'
import '@core/lib/dyslexia.js'
import '@core/lib/contrast.js'

import { createApp } from 'vue'
import { createPinia } from 'pinia'

import App from './App.vue'
import router from './router'
import packageJson from '../package.json'

const app = createApp(App)

app.use(createPinia())
app.use(router)
app.provide('app', {
  version: packageJson.version,
  legalLinks: [],
  hideBreadcrumbs: true,
  appSwitches: [
    { label: 'Wintersehn', url: import.meta.env.VITE_WINTERSEHN_URL ?? 'https://wintersehn.ch' },
    {
      label: 'ATLAS',
      url: import.meta.env.VITE_ATLAS_URL ?? 'https://atlas.wintersehn.ch',
      permission: 'can_view_admin',
    },
  ],
})

app.mount('#app')
