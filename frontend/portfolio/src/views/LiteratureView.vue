<template>
  <BaseBreadcrumbs :items="breadcrumbs" />
  <div class="mx-auto flex w-full max-w-200 flex-1 flex-col gap-12 px-6 pt-4 pb-16">
    <h1 class="font-display text-5xl font-bold tracking-tighter text-wntrs-title">Literatur</h1>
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
  </div>
</template>

<script>
import BaseBreadcrumbs from '@core/components/common/BaseBreadcrumbs.vue'
import CardGridSkeleton from '@core/components/common/CardGridSkeleton.vue'
import LiteratureCard from '@/components/common/LiteratureCard.vue'
import literatureRouteMixin from '@/mixins/literatureRouteMixin.js'

export default {
  name: 'LiteratureView',
  components: { BaseBreadcrumbs, CardGridSkeleton, LiteratureCard },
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
