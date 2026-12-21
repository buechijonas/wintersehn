<template>
  <ContentPage title="Ethos" :breadcrumbs="breadcrumbs">
    <CardGridSkeleton v-if="loading" />
    <CardCategory
      v-for="category in ethosCategories"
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
  name: 'EthosView',
  components: { ContentPage, CardCategory, CardGridSkeleton },
  data() {
    return {
      breadcrumbs: [{ label: 'Ethos', to: '/' }],
    }
  },
  computed: {
    contentStore() {
      return useContentStore()
    },
    loading() {
      return !this.contentStore.items.ethos
    },
    ethosCategories() {
      return this.contentStore.items.ethos?.data ?? []
    },
  },
  mounted() {
    this.contentStore.fetchContent('ethos')
  },
}
</script>
