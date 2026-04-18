<template>
  <div class="dark bg-background min-h-screen">
    <router-view />

    <!-- Global Toast Notifications -->
    <Teleport to="body">
      <div class="fixed top-6 left-1/2 -translate-x-1/2 z-[9999] flex flex-col gap-2 pointer-events-none" style="max-width: 360px; width: 100%;">
        <div
          v-for="toast in toasts"
          :key="toast.id"
          class="px-5 py-3 rounded-2xl backdrop-blur-md shadow-xl text-sm font-medium text-center animate-toast"
          :class="{
            'bg-primary/20 border border-primary/30 text-primary': toast.type === 'success',
            'bg-error/20 border border-error/30 text-error': toast.type === 'error',
            'bg-surface-container/80 border border-outline/20 text-on-surface': toast.type === 'info',
          }"
        >
          {{ toast.message }}
        </div>
      </div>
    </Teleport>
  </div>
</template>

<script setup lang="ts">
import { useToast } from '@/composables/useToast'
const { toasts } = useToast()
</script>

<style>
@keyframes toast-in {
  from {
    opacity: 0;
    transform: translateY(-12px) scale(0.95);
  }
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}
.animate-toast {
  animation: toast-in 0.3s cubic-bezier(0.34, 1.56, 0.64, 1) forwards;
}
</style>
