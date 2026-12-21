<template>
  <BaseBreadcrumbs :items="breadcrumbs" />
  <div class="flex flex-col pb-8 px-6 flex-1">
    <div class="mx-auto w-full max-w-150">
      <h2 class="text-xl font-light my-4">Neuer Eintrag</h2>

      <BaseCard v-if="section" class="p-6">
        <form class="fieldset" @submit.prevent="save">
          <label class="label" for="literature-item-name">Name</label>
          <input id="literature-item-name" v-model="name" type="text" class="input w-full" required />

          <template v-if="section.subtitle">
            <label class="label mt-4" for="literature-item-subtitle">{{ section.subtitle }}</label>
            <input
              id="literature-item-subtitle"
              v-model="subtitle"
              type="text"
              class="input w-full"
            />
          </template>

          <label class="label mt-4">Thumbnail</label>
          <img v-if="thumbnail" :src="thumbnail" alt="" class="size-24 rounded-box object-cover mb-2" />
          <ImageUploadField label="Thumbnail hochladen" @uploaded="onThumbnailUploaded" />

          <p v-if="error" class="text-error text-sm mt-3">{{ error }}</p>

          <div class="flex justify-end gap-4 mt-4">
            <CancelButton to="/admin/literature" />
            <BaseButton type="submit" variant="primary" :disabled="saving">
              <AppIcon name="disk" />
              Speichern
            </BaseButton>
          </div>
        </form>
      </BaseCard>
    </div>
  </div>
</template>

<script>
import BaseBreadcrumbs from '@core/components/common/BaseBreadcrumbs.vue'
import BaseCard from '@core/components/common/BaseCard.vue'
import BaseButton from '@core/components/common/BaseButton.vue'
import AppIcon from '@core/components/common/AppIcon.vue'
import CancelButton from '@core/components/common/CancelButton.vue'
import ImageUploadField from '@core/components/common/ImageUploadField.vue'
import { uniqueSlug } from '@core/lib/slug.js'
import asyncActionMixin from '@core/mixins/asyncActionMixin.js'
import literatureRouteMixin from '@/mixins/literatureRouteMixin.js'

export default {
  name: 'AdminLiteratureItemCreateView',
  components: {
    BaseBreadcrumbs,
    BaseCard,
    BaseButton,
    AppIcon,
    CancelButton,
    ImageUploadField,
  },
  mixins: [asyncActionMixin, literatureRouteMixin],
  data() {
    return {
      name: '',
      subtitle: '',
      thumbnail: '',
    }
  },
  computed: {
    breadcrumbs() {
      return [
        { label: 'Admin', to: '/admin' },
        { label: 'Literatur', to: '/admin/literature' },
        { label: this.section?.title ?? '…' },
      ]
    },
  },
  methods: {
    onThumbnailUploaded(urls) {
      this.thumbnail = urls[0]
    },
    async save() {
      this.error = ''
      if (!this.name.trim()) {
        this.error = 'Name ist erforderlich.'
        return
      }

      const slug = uniqueSlug(this.name.trim(), new Set(this.section.items.map((i) => i.slug)))
      const item = {
        slug,
        name: this.name.trim(),
        subtitle: this.section.subtitle ? this.subtitle.trim() : '',
        thumbnail: this.thumbnail,
        body: '',
      }
      const data = this.sections.map((s, i) =>
        i === this.sectionIndex ? { ...s, items: [...s.items, item] } : s,
      )
      await this.runAction(() => this.contentStore.saveContent('literature', data))
      if (!this.error) this.$router.push(`/admin/literature/${this.section.key}/${slug}`)
    },
  },
}
</script>
