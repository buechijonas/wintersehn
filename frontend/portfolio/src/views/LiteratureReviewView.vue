<template>
  <BaseBreadcrumbs :items="breadcrumbs" />
  <div class="mx-auto flex w-full max-w-200 flex-1 flex-col gap-12 px-6 pt-4 pb-16">
    <h1 class="font-display text-5xl font-bold tracking-tighter text-wntrs-title">Rezension</h1>
    <CardGridSkeleton v-if="loading" :rows="1" />
    <template v-else-if="item">
      <LiteratureHeader :item="item" />
      <MarkdownContent :html="html" placeholder="Noch keine Rezension." class="max-w-170 text-lg" />
    </template>
  </div>
</template>

<script>
import BaseBreadcrumbs from '@core/components/common/BaseBreadcrumbs.vue'
import CardGridSkeleton from '@core/components/common/CardGridSkeleton.vue'
import MarkdownContent from '@core/components/common/MarkdownContent.vue'
import LiteratureHeader from '@/components/common/LiteratureHeader.vue'
import literatureRouteMixin from '@/mixins/literatureRouteMixin.js'

export default {
  name: 'LiteratureReviewView',
  components: { BaseBreadcrumbs, CardGridSkeleton, MarkdownContent, LiteratureHeader },
  mixins: [literatureRouteMixin],
  computed: {
    breadcrumbs() {
      return [{ label: 'Literatur', to: '/literature' }, { label: this.item?.name ?? '…' }]
    },
  },
}
</script>
