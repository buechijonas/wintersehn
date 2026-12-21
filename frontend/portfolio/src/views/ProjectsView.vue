<template>
  <ContentPage title="Projekte" :breadcrumbs="breadcrumbs">
    <CardCategory
      v-for="category in projectCategories"
      :key="category.title"
      :title="category.title"
      :items="category.items"
    />
  </ContentPage>
</template>

<script>
import ContentPage from '@/components/layout/ContentPage.vue'
import CardCategory from '@/components/common/CardCategory.vue'
import { projectCategories } from '@/data/projects.js'

export default {
  name: 'ProjectsView',
  components: { ContentPage, CardCategory },
  data() {
    return {
      breadcrumbs: [{ label: 'Projekte', to: '/' }],
      projectCategories,
    }
  },
}
</script>
