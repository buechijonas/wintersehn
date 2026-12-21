<template>
  <ContentPage title="Lebenslauf" :breadcrumbs="breadcrumbs">
    <CardGridSkeleton v-if="loading" />
    <CardCategory
      v-for="category in cvCategories"
      :key="category.title"
      :title="category.title"
      :items="category.items"
    />
  </ContentPage>
</template>

<script>
import ContentPage from '@/components/layout/ContentPage.vue'
import CardCategory from '@/components/common/CardCategory.vue'
import CardGridSkeleton from '@core/components/common/CardGridSkeleton.vue'
import { useContentStore } from '@core/stores/content.js'

export default {
  name: 'CvView',
  components: { ContentPage, CardCategory, CardGridSkeleton },
  data() {
    return {
      breadcrumbs: [{ label: 'Lebenslauf', to: '/' }],
    }
  },
  computed: {
    contentStore() {
      return useContentStore()
    },
    loading() {
      return !this.contentStore.items.cv
    },
    cvCategories() {
      return this.contentStore.items.cv?.data ?? []
    },
  },
  mounted() {
    this.contentStore.fetchContent('cv')
  },
}
</script>
