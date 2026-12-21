<template>
  <BaseBreadcrumbs :items="breadcrumbs" />
  <component :is="tag" class="mx-auto flex w-full max-w-200 flex-1 flex-col gap-12 px-6 pt-4 pb-16">
    <header class="flex flex-col gap-4">
      <h1 class="font-display text-5xl font-bold tracking-tighter text-wntrs-title">{{ title }}</h1>
      <slot name="header" />
    </header>
    <slot />
  </component>
</template>

<script>
import BaseBreadcrumbs from '@core/components/common/BaseBreadcrumbs.vue'

export default {
  name: 'ContentPage',
  components: { BaseBreadcrumbs },
  props: {
    title: { type: String, required: true },
    breadcrumbs: { type: Array, required: true },
    tag: { type: String, default: 'div' },
  },
}
</script>
