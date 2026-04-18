import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { KnowledgeItem } from '@/types'
import { knowledgeApi } from '@/services/api'

export const useKnowledgeStore = defineStore('knowledge', () => {
  const items = ref<KnowledgeItem[]>([])
  const loading = ref(false)

  async function fetchItems() {
    loading.value = true
    try {
      const res = await knowledgeApi.list()
      items.value = res.data
    } catch {
      items.value = [
        {
          id: '1',
          title: '深度解读：AI 时代的认知局限与突破',
          source: '微信公众号',
          sourceIcon: 'chat',
          summary: '本文探讨了大型语言模型对人类思维方式的影响，指出虽然 AI 提高了生产力，但在处理复杂逻辑和原创性思考上仍面临瓶颈。建议通过建立个人知识体系来对抗信息碎片化。',
          tags: ['人工智能', '思维模型', '生产力'],
          savedAt: '2023.11.24 14:30',
        },
        {
          id: '2',
          title: '未来十年的数字化生存指南',
          source: '网页剪藏',
          sourceIcon: 'language',
          summary: '预测了 Web3 与 AI 融合后的社会形态变化。重点分析了数据资产化的趋势，以及普通人如何利用去中心化工具保护个人隐私与创作价值。',
          tags: ['WEB3', '未来趋势'],
          savedAt: '2023.11.23 09:15',
        },
      ]
    } finally {
      loading.value = false
    }
  }

  async function createItem(data: { title: string; content?: string; summary?: string; tags?: string[]; source_url?: string; source?: string }) {
    const res = await knowledgeApi.create(data)
    items.value.unshift(res.data)
    return res.data
  }

  async function updateItem(id: string, data: { title?: string; content?: string; summary?: string; tags?: string[] }) {
    const res = await knowledgeApi.update(id, data)
    const idx = items.value.findIndex(i => i.id === id)
    if (idx !== -1) items.value[idx] = res.data
    return res.data
  }

  async function deleteItem(id: string) {
    await knowledgeApi.delete(id)
    items.value = items.value.filter(i => i.id !== id)
  }

  return { items, loading, fetchItems, createItem, updateItem, deleteItem }
})
