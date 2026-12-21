<template>
  <BaseBreadcrumbs :items="breadcrumbs" />
  <div class="flex flex-col pb-8 px-6 flex-1">
    <div class="flex flex-col gap-4">
      <CardCategory
        v-for="category in categories"
        :key="category.title"
        :title="category.title"
        :items="category.items"
      />
    </div>
  </div>
</template>

<script>
import BaseBreadcrumbs from '@core/components/common/BaseBreadcrumbs.vue'
import CardCategory from '@/components/common/CardCategory.vue'

export default {
  name: 'AdminView',
  components: { BaseBreadcrumbs, CardCategory },
  data() {
    return {
      breadcrumbs: [{ label: 'Admin', to: '/' }],
      categories: [
        {
          title: 'Zugriff',
          items: [
            { icon: 'permission', label: 'Rollen & Rechte', to: '/admin/roles' },
            { icon: 'people', label: 'Nutzer', to: '/admin/users' },
          ],
        },
        {
          title: 'Inhalte',
          items: [
            { icon: 'country_flags/switzerland', label: 'Über mich', to: '/admin/about' },
            { icon: 'integrity', label: 'Ethos', to: '/admin/ethos' },
            { icon: 'calendar_and_date/hourglass', label: 'Jetzt', to: '/admin/now' },
            { icon: 'computer-science', label: 'Engineering', to: '/admin/engineering' },
            { icon: 'cover-letter', label: 'Lebenslauf', to: '/admin/cv' },
            { icon: 'destination', label: 'Länder', to: '/admin/countries' },
            { icon: 'research', label: 'Literatur', to: '/admin/literature' },
            { icon: 'job_resume/application', label: 'Artikeln', to: '/admin/article' },
            { icon: 'social-media', label: 'Kanäle', to: '/admin/media' },
          ],
        },
        {
          title: 'Rechtliches',
          items: [
            { icon: 'calendar_and_date/verified', label: 'Impressum', to: '/admin/impressum' },
            { icon: 'privacy-policy', label: 'Datenschutzerklärung', to: '/admin/privacy' },
            { icon: 'breakfast/cookies', label: 'Cookierichtlinien', to: '/admin/cookies' },
            { icon: 'calendar_and_date/agreement', label: 'Nutzungsrichtlinien', to: '/admin/terms' },
            { icon: 'law_and_justice/attorney', label: 'Haftungsausschluss', to: '/admin/disclaimer' },
            { icon: 'navigation_maps/placeholder', label: 'Adresse', to: '/admin/address' },
          ],
        },
      ],
    }
  },
}
</script>
