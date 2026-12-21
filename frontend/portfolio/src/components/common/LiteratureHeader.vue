<template>
  <div class="flex items-center gap-4">
    <img
      v-if="item.thumbnail"
      v-bind="squareImage(item.thumbnail, 192)"
      :alt="item.name"
      class="size-24 shrink-0 rounded-box object-cover"
    />
    <div v-else class="size-24 shrink-0 rounded-box bg-base-200"></div>
    <div class="min-w-0">
      <h3 class="text-xl">{{ item.name }}</h3>
      <p v-if="item.subtitle" class="text-wntrs-muted">{{ item.subtitle }}</p>
    </div>
  </div>
</template>

<script>
import { squareImage } from '@core/lib/image.js'

export default {
  name: 'LiteratureHeader',
  props: {
    item: { type: Object, required: true },
  },
  methods: {
    squareImage,
  },
}
</script>
