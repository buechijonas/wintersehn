<template>
  <BaseBreadcrumbs :items="breadcrumbs" />
  <div class="flex flex-col pb-8 px-6 flex-1">
    <div class="mx-auto w-full max-w-200">
      <div class="flex items-center justify-between gap-4 my-4">
        <h2 class="text-xl">Rezension</h2>
        <BaseButton
          v-if="item && canEdit"
          variant="primary"
          :disabled="saving || body === item.body"
          @click="saveBody"
        >
          <AppIcon name="disk" />
          Speichern
        </BaseButton>
      </div>

      <p v-if="error" class="text-error text-sm mb-4">{{ error }}</p>

      <template v-if="item">
        <BaseCard class="p-6 mb-4">
          <div class="flex items-start gap-4">
            <div class="flex shrink-0 flex-col gap-2">
              <img
                v-if="item.thumbnail"
                v-bind="squareImage(item.thumbnail, 192)"
                alt=""
                class="size-24 rounded-box object-cover"
              />
              <div v-else class="size-24 rounded-box bg-base-200"></div>
              <ImageUploadField
                v-if="canEdit"
                label="Ändern"
                @uploaded="(urls) => persistItem({ thumbnail: urls[0] })"
              />
              <BaseButton v-if="canEdit" type="button" @click="searchingCover = !searchingCover">
                Cover suchen
              </BaseButton>
            </div>
            <div class="flex min-w-0 flex-1 flex-col gap-2">
              <input
                type="text"
                placeholder="Name"
                class="input w-full"
                :value="item.name"
                :disabled="!canEdit"
                @change="updateItem('name', $event.target.value)"
              />
              <input
                v-if="section.subtitle"
                type="text"
                :placeholder="section.subtitle"
                class="input w-full"
                :value="item.subtitle"
                :disabled="!canEdit"
                @change="updateItem('subtitle', $event.target.value)"
              />
            </div>
          </div>
          <LiteratureCoverSearch
            v-if="searchingCover"
            :section="section.key"
            :query="item.name"
            class="mt-4"
            @picked="onCoverPicked"
          />
        </BaseCard>

        <MarkdownEditor
          v-if="canEdit"
          v-model="body"
          preview-url="/api/content/markdown/preview/"
        />
        <BaseCard v-else class="p-6">
          <MarkdownContent :html="html" placeholder="Noch kein Text." />
        </BaseCard>
      </template>
    </div>
  </div>
</template>

<script>
import BaseBreadcrumbs from '@core/components/common/BaseBreadcrumbs.vue'
import BaseCard from '@core/components/common/BaseCard.vue'
import BaseButton from '@core/components/common/BaseButton.vue'
import AppIcon from '@core/components/common/AppIcon.vue'
import ImageUploadField from '@core/components/common/ImageUploadField.vue'
import MarkdownContent from '@core/components/common/MarkdownContent.vue'
import MarkdownEditor from '@core/components/common/MarkdownEditor.vue'
import LiteratureCoverSearch from '@/components/common/LiteratureCoverSearch.vue'
import { squareImage } from '@core/lib/image.js'
import { useAuthStore } from '@core/stores/auth.js'
import asyncActionMixin from '@core/mixins/asyncActionMixin.js'
import literatureRouteMixin from '@/mixins/literatureRouteMixin.js'

export default {
  name: 'AdminLiteratureReviewView',
  components: {
    BaseBreadcrumbs,
    BaseCard,
    BaseButton,
    AppIcon,
    ImageUploadField,
    LiteratureCoverSearch,
    MarkdownContent,
    MarkdownEditor,
  },
  mixins: [asyncActionMixin, literatureRouteMixin],
  data() {
    return {
      body: '',
      searchingCover: false,
    }
  },
  computed: {
    authStore() {
      return useAuthStore()
    },
    canEdit() {
      return !!this.authStore.user?.can_change_literature
    },
    breadcrumbs() {
      return [
        { label: 'Admin', to: '/admin' },
        { label: 'Literatur', to: '/admin/literature' },
        { label: this.item?.name ?? '…' },
      ]
    },
  },
  watch: {
    'item.body': {
      immediate: true,
      handler(body) {
        this.body = body ?? ''
      },
    },
  },
  methods: {
    squareImage,
    persistItem(patch) {
      const data = this.sections.map((section, i) =>
        i === this.sectionIndex
          ? {
              ...section,
              items: section.items.map((item, j) =>
                j === this.itemIndex ? { ...item, ...patch } : item,
              ),
            }
          : section,
      )
      return this.runAction(() => this.contentStore.saveContent('literature', data))
    },
    updateItem(field, value) {
      const trimmed = value.trim()
      if (trimmed === (this.item[field] ?? '')) return
      this.persistItem({ [field]: trimmed })
    },
    async onCoverPicked({ thumbnail }) {
      await this.persistItem({ thumbnail })
      this.searchingCover = false
    },
    saveBody() {
      this.persistItem({ body: this.body })
    },
  },
}
</script>
