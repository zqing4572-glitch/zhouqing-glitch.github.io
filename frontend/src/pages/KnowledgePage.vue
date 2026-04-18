<template>
  <div class="page-container px-5 max-w-lg mx-auto">
    <AppHeader title="节律执行助手" @settings="router.push('/settings')" />
    <div class="pt-6">
      <div class="flex justify-between items-end mb-8">
        <h2 class="font-headline text-5xl font-extrabold tracking-tighter">知识库</h2>
        <span class="font-label text-[10px] uppercase tracking-[0.2em] text-primary/60">Knowledge Base</span>
      </div>

      <!-- Search -->
      <div class="relative mb-8">
        <div class="bg-surface-container-low rounded-full px-6 py-4 flex items-center gap-3 focus-within:ring-2 focus-within:ring-primary/20 transition-all">
          <span class="material-symbols-outlined text-outline">search</span>
          <input v-model="searchKeyword" type="text" placeholder="搜索你的私人知识源..." class="bg-transparent border-none focus:outline-none w-full text-on-surface placeholder:text-outline text-sm" />
          <span class="material-symbols-outlined text-outline">mic</span>
        </div>
      </div>

      <!-- Tabs -->
      <div class="flex gap-6 mb-10 overflow-x-auto">
        <button
          v-for="tab in tabs"
          :key="tab"
          class="font-bold relative whitespace-nowrap"
          :class="activeTab === tab ? 'text-primary' : 'text-outline hover:text-on-surface'"
          @click="activeTab = tab"
        >
          {{ tab }}
          <span v-if="activeTab === tab" class="absolute -bottom-2 left-0 w-full h-0.5 signature-gradient rounded-full"></span>
        </button>
      </div>

      <!-- Loading -->
      <div v-if="knowledgeStore.loading" class="text-center py-8">
        <span class="material-symbols-outlined text-primary animate-spin">progress_activity</span>
      </div>

      <!-- Cards -->
      <div v-else class="space-y-6">
        <div
          v-for="item in filteredItems"
          :key="item.id"
          class="bg-surface-container-low rounded-3xl p-6"
          style="box-shadow: inset 0 1px 0 0 rgba(76, 215, 246, 0.1);"
        >
          <div class="flex items-start justify-between mb-4">
            <div class="flex items-center gap-3">
              <div class="w-10 h-10 rounded-xl bg-surface-container-high flex items-center justify-center">
                <span class="material-symbols-outlined text-primary">{{ item.sourceIcon }}</span>
              </div>
              <div>
                <h3 class="font-headline font-bold text-lg leading-tight">{{ item.title }}</h3>
                <p class="text-[10px] text-outline font-label tracking-wider mt-1">来源: {{ item.source }}</p>
              </div>
            </div>
            <div class="flex gap-2">
              <button @click="openEdit(item)" class="w-8 h-8 rounded-lg bg-surface-container-high flex items-center justify-center hover:bg-primary/10 transition-colors">
                <span class="material-symbols-outlined text-outline text-sm">edit</span>
              </button>
              <button @click="handleDelete(item.id)" class="w-8 h-8 rounded-lg bg-surface-container-high flex items-center justify-center hover:bg-error/10 transition-colors">
                <span class="material-symbols-outlined text-error text-sm">delete</span>
              </button>
            </div>
          </div>
          <div class="mb-5 bg-surface-container-lowest/50 p-4 rounded-2xl">
            <div class="flex items-center gap-2 mb-2">
              <span class="material-symbols-outlined text-primary text-xs">auto_awesome</span>
              <span class="text-[10px] font-label text-primary uppercase font-bold tracking-widest">AI 摘要</span>
            </div>
            <p class="text-on-surface-variant text-sm leading-relaxed">{{ item.summary }}</p>
          </div>
          <div class="flex flex-wrap gap-2 mb-4">
            <span v-for="tag in item.tags" :key="tag" class="px-3 py-1 bg-surface-container-highest text-primary text-[10px] font-bold rounded-full uppercase">{{ tag }}</span>
          </div>
          <div class="flex justify-between items-center text-outline text-[10px] font-label">
            <span>{{ item.savedAt }}</span>
            <div class="flex gap-3">
              <span class="material-symbols-outlined text-sm cursor-pointer" @click="handleBookmark">bookmark</span>
              <span class="material-symbols-outlined text-sm cursor-pointer" @click="handleShare">share</span>
            </div>
          </div>
        </div>

        <!-- Empty -->
        <div v-if="filteredItems.length === 0" class="text-center py-12">
          <span class="material-symbols-outlined text-outline text-4xl mb-3">library_books</span>
          <p class="text-outline text-sm">暂无知识条目</p>
        </div>
      </div>
    </div>

    <!-- Add FAB -->
    <button
      @click="showAddModal = true"
      class="fixed right-6 bottom-24 w-14 h-14 rounded-full signature-gradient shadow-lg flex items-center justify-center ambient-glow active:scale-95 transition-transform z-40"
    >
      <span class="material-symbols-outlined text-on-primary" style="font-variation-settings:'FILL'1">add</span>
    </button>

    <!-- Add / Edit Modal -->
    <div v-if="showAddModal || editingItem" class="fixed inset-0 z-50 flex items-center justify-center bg-black/50 backdrop-blur-sm" @click.self="closeModal">
      <div class="w-full max-w-lg bg-surface-container rounded-3xl p-6 animate-slide-up mx-6 max-h-[85vh] overflow-y-auto">
        <div class="flex justify-between items-center mb-6">
          <h3 class="font-headline font-bold text-xl">{{ editingItem ? '编辑知识' : '新增知识' }}</h3>
          <button @click="closeModal" class="p-2 rounded-full hover:bg-white/5">
            <span class="material-symbols-outlined text-outline">close</span>
          </button>
        </div>
        <div class="space-y-4">
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">标题</label>
            <input v-model="form.title" type="text" placeholder="输入标题..."
              class="w-full bg-surface-container-low px-5 py-4 rounded-2xl text-on-surface placeholder:text-outline focus:outline-none focus:ring-2 focus:ring-primary/30" />
          </div>
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">摘要</label>
            <textarea v-model="form.summary" placeholder="AI 摘要内容..."
              class="w-full bg-surface-container-low px-5 py-4 rounded-2xl text-on-surface placeholder:text-outline focus:outline-none focus:ring-2 focus:ring-primary/30 min-h-[80px] resize-none"></textarea>
          </div>
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">标签（逗号分隔）</label>
            <input v-model="tagsInput" type="text" placeholder="人工智能, 思维模型"
              class="w-full bg-surface-container-low px-5 py-4 rounded-2xl text-on-surface placeholder:text-outline focus:outline-none focus:ring-2 focus:ring-primary/30" />
          </div>
          <div class="flex gap-3 pt-2">
            <button @click="closeModal"
              class="flex-1 py-4 rounded-2xl border border-outline text-outline font-bold flex items-center justify-center gap-2 transition-colors hover:bg-surface-container-high">
              <span class="material-symbols-outlined">close</span>
              取消
            </button>
            <button @click="handleSave" :disabled="saving || !form.title.trim()"
              class="flex-1 py-4 signature-gradient rounded-2xl text-on-primary font-bold flex items-center justify-center gap-2 active:scale-95 transition-transform disabled:opacity-40">
              <span v-if="saving" class="material-symbols-outlined animate-spin">progress_activity</span>
              <span v-else class="material-symbols-outlined">check</span>
              {{ saving ? '保存中...' : '确认' }}
            </button>
          </div>
        </div>
      </div>
    </div>

    <BottomNav />
  </div>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'
import { ref, computed, onMounted } from 'vue'
import AppHeader from '@/components/AppHeader.vue'
import BottomNav from '@/components/BottomNav.vue'
import { useKnowledgeStore } from '@/stores/knowledge'
import { useToast } from '@/composables/useToast'

const router = useRouter()

const knowledgeStore = useKnowledgeStore()
const toast = useToast()
const activeTab = ref('全部')
const searchKeyword = ref('')
const tabs = ['全部', '稍后阅读', '收藏', '笔记']
const showAddModal = ref(false)
const editingItem = ref<any>(null)
const saving = ref(false)
const tagsInput = ref('')
const form = ref({ title: '', summary: '', content: '' })

onMounted(() => {
  knowledgeStore.fetchItems().catch(() => {})
})

const filteredItems = computed(() => {
  let items = knowledgeStore.items
  if (searchKeyword.value.trim()) {
    const kw = searchKeyword.value.toLowerCase()
    items = items.filter(i =>
      i.title.toLowerCase().includes(kw) ||
      (i.summary || '').toLowerCase().includes(kw) ||
      i.tags.some((t: string) => t.toLowerCase().includes(kw))
    )
  }
  return items
})

function openEdit(item: any) {
  editingItem.value = item
  form.value = { title: item.title, summary: item.summary || '', content: item.content || '' }
  tagsInput.value = (item.tags || []).join(', ')
}

function closeModal() {
  showAddModal.value = false
  editingItem.value = null
  form.value = { title: '', summary: '', content: '' }
  tagsInput.value = ''
  saving.value = false
}

function parseTags(input: string): string[] {
  return input.split(',').map(t => t.trim()).filter(Boolean)
}

async function handleSave() {
  if (!form.value.title.trim()) return
  saving.value = true
  const data = {
    title: form.value.title,
    summary: form.value.summary || undefined,
    content: form.value.content || undefined,
    tags: parseTags(tagsInput.value),
    source: 'manual',
  }
  try {
    if (editingItem.value) {
      await knowledgeStore.updateItem(editingItem.value.id, data)
      toast.success('修改成功')
    } else {
      await knowledgeStore.createItem(data)
      toast.success('添加成功')
    }
    closeModal()
  } catch {
    toast.error(editingItem.value ? '修改失败' : '添加失败')
  } finally {
    saving.value = false
  }
}

async function handleDelete(id: string) {
  if (!confirm('确认删除该知识条目？')) return
  try {
    await knowledgeStore.deleteItem(id)
    toast.success('已删除')
  } catch {
    toast.error('删除失败')
  }
}

function handleBookmark() {
  toast.info('已收藏')
}

function handleShare() {
  toast.info('分享链接已复制')
}
</script>

<style scoped>
@keyframes modal-in {
  from { opacity: 0; transform: scale(0.95); }
  to { opacity: 1; transform: scale(1); }
}
.animate-slide-up { animation: modal-in 0.2s ease-out; }
</style>
