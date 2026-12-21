import { useContentStore } from '@core/stores/content.js'

export default {
  computed: {
    contentStore() {
      return useContentStore()
    },
    loading() {
      return !this.contentStore.items.literature
    },
    sections() {
      return this.contentStore.items.literature?.data ?? []
    },
    sectionIndex() {
      return this.sections.findIndex((section) => section.key === this.$route.params.section)
    },
    section() {
      return this.sections[this.sectionIndex] ?? null
    },
    itemIndex() {
      return this.section?.items.findIndex((item) => item.slug === this.$route.params.item) ?? -1
    },
    item() {
      return this.section?.items[this.itemIndex] ?? null
    },
    html() {
      return this.contentStore.items.literature?.html?.[this.section?.key]?.[this.item?.slug] ?? ''
    },
  },
  mounted() {
    this.contentStore.fetchContent('literature')
  },
}
