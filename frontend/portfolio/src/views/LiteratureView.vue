<template>
  <ContentPage title="Literatur" :breadcrumbs="breadcrumbs">
    <CardGridSkeleton v-if="loading" :rows="1" />
    <template v-else>
      <div v-for="section in filledSections" :key="section.key">
        <h2 class="text-xl my-4 text-center lg:text-left">{{ section.title }}</h2>
        <div class="flex flex-wrap justify-center gap-4 lg:justify-start">
          <LiteratureCard
            v-for="item in section.items"
            :key="item.slug"
            :item="item"
            :to="`/literature/${section.key}/${item.slug}`"
          />
        </div>
      </div>
      <p v-if="!filledSections.length" class="text-wntrs-muted">Noch keine Einträge vorhanden.</p>
    </template>
  </ContentPage>
</template>

<script>
import ContentPage from '@/components/layout/ContentPage.vue'
import CardGridSkeleton from '@core/components/common/CardGridSkeleton.vue'
import LiteratureCard from '@/components/common/LiteratureCard.vue'
import literatureRouteMixin from '@/mixins/literatureRouteMixin.js'

export default {
  name: 'LiteratureView',
  components: { ContentPage, CardGridSkeleton, LiteratureCard },
  mixins: [literatureRouteMixin],
  data() {
    return {
      breadcrumbs: [{ label: 'Literatur' }],
    }
  },
  computed: {
    filledSections() {
      return this.sections.filter((section) => section.items.length)
    },
  },
}
</script>
