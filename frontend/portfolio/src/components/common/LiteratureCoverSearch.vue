<template>
  <div>
    <p v-if="error" class="text-error text-sm">{{ error }}</p>
    <p v-else-if="searching" class="text-wntrs-muted text-sm">Suche läuft…</p>
    <p v-else-if="searched && !results.length" class="text-wntrs-muted text-sm">Keine Treffer.</p>
    <div v-if="results.length" class="grid grid-cols-2 gap-4 sm:grid-cols-4">
      <button
        v-for="result in results"
        :key="result.cover"
        type="button"
        class="group flex flex-col gap-1 text-left"
        :disabled="saving"
        @click="pick(result)"
      >
        <img
          :src="result.cover"
          alt=""
          class="aspect-square w-full rounded-box object-cover transition-opacity group-hover:opacity-80"
        />
        <span class="text-wntrs-slate text-sm line-clamp-2">{{ result.name }}</span>
        <span v-if="result.subtitle" class="text-wntrs-muted text-xs line-clamp-1">
          {{ result.subtitle }}
        </span>
      </button>
    </div>
  </div>
</template>

<script>
import asyncActionMixin from '@core/mixins/asyncActionMixin.js'
import { useContentStore } from '@core/stores/content.js'

const MIN_QUERY_LENGTH = 2

export default {
  name: 'LiteratureCoverSearch',
  mixins: [asyncActionMixin],
  props: {
    section: { type: String, required: true },
    query: { type: String, default: '' },
  },
  emits: ['picked'],
  data() {
    return {
      results: [],
      searching: false,
      searched: false,
      latest: 0,
    }
  },
  computed: {
    contentStore() {
      return useContentStore()
    },
  },
  watch: {
    query: {
      immediate: true,
      handler: 'search',
    },
  },
  methods: {
    async search() {
      const request = ++this.latest
      this.error = ''
      if (this.query.length < MIN_QUERY_LENGTH) {
        this.results = []
        this.searching = false
        this.searched = false
        return
      }
      this.searching = true
      try {
        const results = await this.contentStore.searchCovers(this.section, this.query)
        if (request !== this.latest) return
        this.results = results
        this.searched = true
      } catch (e) {
        if (request !== this.latest) return
        this.results = []
        this.error = e.message
      } finally {
        if (request === this.latest) this.searching = false
      }
    },
    pick({ name, subtitle, cover }) {
      return this.runAction(async () => {
        const thumbnail = await this.contentStore.importCover(cover)
        this.$emit('picked', { name, subtitle, thumbnail })
      })
    },
  },
}
</script>
