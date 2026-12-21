<template>
  <ContentPage tag="article" :title="page?.title ?? label" :breadcrumbs="breadcrumbs">
    <LegalContent v-if="page" :page="page" :html="html" />
    <div v-else class="flex max-w-150 flex-col gap-3">
      <div class="skeleton h-6 w-48"></div>
      <div class="skeleton h-4 w-full"></div>
      <div class="skeleton h-4 w-full"></div>
      <div class="skeleton h-4 w-3/4"></div>
    </div>
  </ContentPage>
</template>

<script>
import ContentPage from '@/components/layout/ContentPage.vue'
import LegalContent from '@/components/legal/LegalContent.vue'
import { useContentStore } from '@core/stores/content.js'

export default {
  name: 'LegalContentLoader',
  components: { ContentPage, LegalContent },
  props: {
    contentKey: { type: String, required: true },
    label: { type: String, required: true },
  },
  computed: {
    contentStore() {
      return useContentStore()
    },
    breadcrumbs() {
      return [{ label: this.label, to: '/' }]
    },
    page() {
      return this.contentStore.items[this.contentKey]?.data
    },
    html() {
      return this.contentStore.items[this.contentKey]?.html ?? ''
    },
  },
  mounted() {
    this.contentStore.fetchContent(this.contentKey)
  },
}
</script>
