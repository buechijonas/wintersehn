<template>
  <ContentPage title="Rezension" :breadcrumbs="breadcrumbs">
    <CardGridSkeleton v-if="loading" :rows="1" />
    <template v-else-if="item">
      <LiteratureHeader :item="item" />
      <MarkdownContent :html="html" placeholder="Noch keine Rezension." class="max-w-170 text-lg" />
    </template>
  </ContentPage>
</template>

<script>
import ContentPage from '@/components/layout/ContentPage.vue'
import CardGridSkeleton from '@core/components/common/CardGridSkeleton.vue'
import MarkdownContent from '@core/components/common/MarkdownContent.vue'
import LiteratureHeader from '@/components/common/LiteratureHeader.vue'
import literatureRouteMixin from '@/mixins/literatureRouteMixin.js'

export default {
  name: 'LiteratureReviewView',
  components: { ContentPage, CardGridSkeleton, MarkdownContent, LiteratureHeader },
  mixins: [literatureRouteMixin],
  computed: {
    breadcrumbs() {
      return [{ label: 'Literatur', to: '/literature' }, { label: this.item?.name ?? '…' }]
    },
  },
}
</script>
