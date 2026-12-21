<template>
  <ContentPage title="Über mich" :breadcrumbs="breadcrumbs">
    <div v-if="loading" class="flex max-w-150 flex-col gap-4">
      <div v-for="row in 5" :key="row" class="skeleton h-6 w-full"></div>
    </div>
    <dl v-else class="grid max-w-150 grid-cols-[auto_1fr] gap-x-8 gap-y-4">
      <template v-for="row in aboutRows" :key="row.label">
        <dt class="text-wntrs-muted">{{ row.label }}</dt>
        <dd class="flex items-center gap-2">
          <img v-if="row.icon" class="size-5" :src="countries[row.icon]" alt="" />
          {{ row.value }}
        </dd>
      </template>
    </dl>
  </ContentPage>
</template>

<script>
import ContentPage from '@/components/layout/ContentPage.vue'
import { countries } from '@core/assets/images.js'
import { useContentStore } from '@core/stores/content.js'

export default {
  name: 'AboutView',
  components: { ContentPage },
  data() {
    return {
      countries,
      breadcrumbs: [{ label: 'Über mich', to: '/' }],
    }
  },
  computed: {
    contentStore() {
      return useContentStore()
    },
    loading() {
      return !this.contentStore.items.about
    },
    aboutRows() {
      return this.contentStore.items.about?.data ?? []
    },
  },
  mounted() {
    this.contentStore.fetchContent('about')
  },
}
</script>
