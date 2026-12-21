<template>
  <ContentPage :title="album?.title ?? ''" :breadcrumbs="breadcrumbs">
    <CardGridSkeleton v-if="loading" :rows="1" />
    <template v-else>
      <p v-if="!images.length" class="text-wntrs-muted">Noch keine Bilder in diesem Album.</p>
      <div v-else class="columns-2 sm:columns-3 lg:columns-4 gap-2">
        <img
          v-for="(image, imageIndex) in images"
          :key="image"
          :src="image"
          alt=""
          class="w-full mb-2 rounded-box cursor-pointer break-inside-avoid"
          @click="openLightbox(imageIndex)"
        />
      </div>
    </template>
  </ContentPage>

  <ImageLightbox ref="lightbox" :images="images" />
</template>

<script>
import ContentPage from '@/components/layout/ContentPage.vue'
import CardGridSkeleton from '@core/components/common/CardGridSkeleton.vue'
import ImageLightbox from '@core/components/common/ImageLightbox.vue'
import countryAlbumRouteMixin from '@/mixins/countryAlbumRouteMixin.js'

export default {
  name: 'AlbumView',
  components: { ContentPage, CardGridSkeleton, ImageLightbox },
  mixins: [countryAlbumRouteMixin],
  computed: {
    images() {
      return this.album?.images ?? []
    },
    breadcrumbs() {
      return [
        { label: 'Länder', to: '/countries' },
        {
          label: this.country?.label ?? '…',
          to: `/countries/${this.sectionIndex}/${this.itemIndex}`,
        },
        { label: this.album?.title ?? '…' },
      ]
    },
  },
  methods: {
    openLightbox(index) {
      this.$refs.lightbox?.open(index)
    },
  },
}
</script>
