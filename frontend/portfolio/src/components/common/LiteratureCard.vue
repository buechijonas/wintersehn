<template>
  <router-link :to="to" class="group flex w-40 shrink-0 flex-col gap-1">
    <img
      v-if="item.thumbnail"
      v-bind="squareImage(item.thumbnail, 192)"
      :alt="item.name"
      class="aspect-square w-full rounded-box object-cover transition-opacity group-hover:opacity-80"
    />
    <div v-else class="aspect-square w-full rounded-box bg-base-200"></div>
    <p class="text-wntrs-slate text-sm line-clamp-2 text-ellipsis">{{ item.name }}</p>
    <p v-if="item.subtitle" class="text-wntrs-muted text-xs line-clamp-1 text-ellipsis">
      {{ item.subtitle }}
    </p>
  </router-link>
</template>

<script>
import { squareImage } from '@core/lib/image.js'

export default {
  name: 'LiteratureCard',
  props: {
    item: { type: Object, required: true },
    to: { type: String, required: true },
  },
  methods: {
    squareImage,
  },
}
</script>
