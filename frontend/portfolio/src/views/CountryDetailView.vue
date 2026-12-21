<template>
  <ContentPage :title="country?.label ?? ''" :breadcrumbs="breadcrumbs">
    <CardGridSkeleton v-if="loading" :rows="1" />
    <template v-else>
      <p v-if="!albums.length" class="text-wntrs-muted">Noch keine Alben vorhanden.</p>
      <div v-else class="flex flex-wrap justify-center gap-2 lg:justify-start">
        <AlbumCard
          v-for="(album, albumIndex) in albums"
          :key="album.title + albumIndex"
          :title="album.title"
          :thumbnail="album.thumbnail"
          :to="`/countries/${sectionIndex}/${itemIndex}/${albumIndex}`"
        />
      </div>
    </template>
  </ContentPage>
</template>

<script>
import ContentPage from '@/components/layout/ContentPage.vue'
import AlbumCard from '@/components/common/AlbumCard.vue'
import CardGridSkeleton from '@core/components/common/CardGridSkeleton.vue'
import countryAlbumRouteMixin from '@/mixins/countryAlbumRouteMixin.js'

export default {
  name: 'CountryDetailView',
  components: { ContentPage, AlbumCard, CardGridSkeleton },
  mixins: [countryAlbumRouteMixin],
  computed: {
    albums() {
      return this.country?.albums ?? []
    },
    breadcrumbs() {
      return [{ label: 'Länder', to: '/countries' }, { label: this.country?.label ?? '…' }]
    },
  },
}
</script>
