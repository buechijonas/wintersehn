export function visibleNavigationItems(items, user) {
  return items.filter((item) => {
    if (item.requiresAuth && !user) return false
    if (item.permission && !item.disabled) return Boolean(user?.[item.permission])
    return true
  })
}
