<template>
  <BaseBreadcrumbs :items="breadcrumbs" />
  <div class="flex flex-col pb-8 px-6 flex-1">
    <div class="mx-auto w-full max-w-200">
      <h2 class="text-xl my-4">Literatur</h2>

      <p v-if="error" class="text-error text-sm mb-4">{{ error }}</p>

      <div class="flex flex-col gap-4">
        <BaseCard v-for="(section, sectionIndex) in sections" :key="section.key" class="p-6">
          <h3 class="mb-4">{{ section.title }}</h3>

          <SortableList
            :items="section.items"
            :disabled="!canEdit"
            class="flex flex-wrap gap-4"
            @reorder="(items) => reorderItems(sectionIndex, items)"
          >
            <template #default="{ item, index: itemIndex }">
              <div class="relative shrink-0">
                <LiteratureCard :item="item" :to="`/admin/literature/${section.key}/${item.slug}`" />
                <DeleteButton
                  v-if="canEdit"
                  class="absolute top-2 right-2"
                  :disabled="saving"
                  @click="askRemoveItem(sectionIndex, itemIndex)"
                />
              </div>
            </template>

            <template #append>
              <BaseCard
                v-if="canEdit"
                tag="router-link"
                :to="`/admin/literature/${section.key}/create`"
                class="size-40 shrink-0 flex items-center justify-center p-4 hover:bg-base-200"
              >
                <span class="text-4xl text-wntrs-muted leading-none">+</span>
              </BaseCard>
            </template>
          </SortableList>
        </BaseCard>
      </div>
    </div>
  </div>

  <ConfirmDialog
    ref="confirmDialog"
    :title="dialogTitle"
    :message="dialogMessage"
    @confirm="onConfirmDelete"
  />
</template>

<script>
import BaseBreadcrumbs from '@core/components/common/BaseBreadcrumbs.vue'
import BaseCard from '@core/components/common/BaseCard.vue'
import DeleteButton from '@core/components/common/DeleteButton.vue'
import ConfirmDialog from '@core/components/common/ConfirmDialog.vue'
import SortableList from '@core/components/common/SortableList.vue'
import LiteratureCard from '@/components/common/LiteratureCard.vue'
import { useAuthStore } from '@core/stores/auth.js'
import confirmDeleteMixin from '@core/mixins/confirmDeleteMixin.js'
import asyncActionMixin from '@core/mixins/asyncActionMixin.js'
import literatureRouteMixin from '@/mixins/literatureRouteMixin.js'

export default {
  name: 'AdminLiteratureView',
  components: {
    BaseBreadcrumbs,
    BaseCard,
    DeleteButton,
    ConfirmDialog,
    SortableList,
    LiteratureCard,
  },
  mixins: [confirmDeleteMixin, asyncActionMixin, literatureRouteMixin],
  data() {
    return {
      breadcrumbs: [
        { label: 'Admin', to: '/admin' },
        { label: 'Literatur' },
      ],
    }
  },
  computed: {
    authStore() {
      return useAuthStore()
    },
    canEdit() {
      return !!this.authStore.user?.can_change_literature
    },
  },
  methods: {
    persist(data) {
      return this.runAction(() => this.contentStore.saveContent('literature', data))
    },
    reorderItems(sectionIndex, items) {
      this.persist(
        this.sections.map((section, i) => (i === sectionIndex ? { ...section, items } : section)),
      )
    },
    askRemoveItem(sectionIndex, itemIndex) {
      const { name } = this.sections[sectionIndex].items[itemIndex]
      this.confirmRemoval('Eintrag löschen', `Möchtest du "${name}" wirklich löschen?`, () =>
        this.persist(
          this.sections.map((section, i) =>
            i === sectionIndex
              ? { ...section, items: section.items.filter((_, j) => j !== itemIndex) }
              : section,
          ),
        ),
      )
    },
  },
}
</script>
