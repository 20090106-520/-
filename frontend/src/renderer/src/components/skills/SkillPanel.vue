<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { listSkills, invokeSkill, listSkillCategories } from '@renderer/api/skills'
import { ElMessage } from 'element-plus'

const skills = ref<any[]>([])
const categories = ref<any[]>([])
const loading = ref(false)
const activeCategory = ref('')
const invoking = ref(false)
const selectedSkill = ref<any>(null)
const invokePrompt = ref('')
const projectId = ref<number | null>(null)

const filteredSkills = computed(() => {
  if (!activeCategory.value) return skills.value
  return skills.value.filter((s: any) => s.category === activeCategory.value)
})

const categoryColors: Record<string, string> = {
  writing: '#409EFF',
  analysis: '#E6A23C',
  management: '#67C23A',
  creative: '#F56C6C',
}

const categoryLabels: Record<string, string> = {
  writing: '写作',
  analysis: '分析',
  management: '管理',
  creative: '创意',
}

async function loadSkills() {
  loading.value = true
  try {
    const res: any = await listSkills()
    if (res.data?.success) {
      skills.value = res.data.skills || []
    }
  } catch (e) {
    console.error('加载技能失败', e)
  } finally {
    loading.value = false
  }
}

async function loadCategories() {
  try {
    const res: any = await listSkillCategories()
    if (res.data?.success) {
      categories.value = res.data.categories || []
    }
  } catch (e) {
    console.error('加载分类失败', e)
  }
}

async function handleInvoke() {
  if (!selectedSkill.value || !projectId.value) {
    ElMessage.warning('请选择技能并确保项目已加载')
    return
  }
  invoking.value = true
  try {
    const res: any = await invokeSkill(
      selectedSkill.value.name,
      projectId.value,
      invokePrompt.value
    )
    if (res.data?.success) {
      ElMessage.success(res.data.message || '技能调用成功')
    } else {
      ElMessage.error(res.data?.error || '技能调用失败')
    }
  } catch (e: any) {
    ElMessage.error(e.message || '技能调用异常')
  } finally {
    invoking.value = false
  }
}

function selectSkill(skill: any) {
  selectedSkill.value = skill
}

onMounted(() => {
  loadSkills()
  loadCategories()
  const projStr = localStorage.getItem('currentProjectId')
  if (projStr) projectId.value = parseInt(projStr, 10)
})
</script>

<template>
  <div class="skill-panel">
    <div class="skill-header">
      <h3>写作技能</h3>
      <el-button size="small" @click="loadSkills" :loading="loading">刷新</el-button>
    </div>

    <div class="skill-categories">
      <el-tag
        :type="activeCategory === '' ? '' : 'info'"
        :effect="activeCategory === '' ? 'dark' : 'plain'"
        class="category-tag"
        @click="activeCategory = ''"
      >
        全部
      </el-tag>
      <el-tag
        v-for="cat in categories"
        :key="cat.name"
        :type="activeCategory === cat.name ? '' : 'info'"
        :effect="activeCategory === cat.name ? 'dark' : 'plain'"
        :color="activeCategory === cat.name ? categoryColors[cat.name] : ''"
        class="category-tag"
        @click="activeCategory = cat.name"
      >
        {{ categoryLabels[cat.name] || cat.name }} ({{ cat.count }})
      </el-tag>
    </div>

    <div class="skill-list">
      <div
        v-for="skill in filteredSkills"
        :key="skill.name"
        class="skill-card"
        :class="{ active: selectedSkill?.name === skill.name }"
        @click="selectSkill(skill)"
      >
        <div class="skill-card-header">
          <span class="skill-label">{{ skill.label }}</span>
          <el-tag size="small" :color="categoryColors[skill.category]" effect="dark" class="skill-category-tag">
            {{ categoryLabels[skill.category] || skill.category }}
          </el-tag>
        </div>
        <div class="skill-desc">{{ skill.description }}</div>
        <div v-if="skill.tools?.length" class="skill-tools">
          <el-tag v-for="t in skill.tools.slice(0, 3)" :key="t" size="small" type="info" class="tool-tag">
            {{ t }}
          </el-tag>
          <el-tag v-if="skill.tools.length > 3" size="small" type="info" class="tool-tag">
            +{{ skill.tools.length - 3 }}
          </el-tag>
        </div>
      </div>
    </div>

    <div v-if="selectedSkill" class="skill-invoke">
      <h4>{{ selectedSkill.label }}</h4>
      <p class="invoke-desc">{{ selectedSkill.description }}</p>
      <el-input
        v-model="invokePrompt"
        type="textarea"
        :rows="3"
        placeholder="输入你的创作要求..."
        class="invoke-input"
      />
      <el-button
        type="primary"
        :loading="invoking"
        @click="handleInvoke"
        class="invoke-btn"
      >
        调用技能
      </el-button>
    </div>
  </div>
</template>

<style scoped>
.skill-panel {
  padding: 12px;
  height: 100%;
  overflow-y: auto;
}

.skill-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.skill-header h3 {
  margin: 0;
  font-size: 16px;
}

.skill-categories {
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
  margin-bottom: 12px;
}

.category-tag {
  cursor: pointer;
  user-select: none;
}

.skill-list {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  margin-bottom: 16px;
}

.skill-card {
  border: 1px solid var(--el-border-color-lighter);
  border-radius: 8px;
  padding: 10px;
  cursor: pointer;
  transition: all 0.2s;
}

.skill-card:hover {
  border-color: var(--el-color-primary-light-3);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.skill-card.active {
  border-color: var(--el-color-primary);
  background: var(--el-color-primary-light-9);
}

.skill-card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 6px;
}

.skill-label {
  font-weight: 600;
  font-size: 14px;
}

.skill-category-tag {
  border: none;
  font-size: 11px;
}

.skill-desc {
  font-size: 12px;
  color: var(--el-text-color-secondary);
  line-height: 1.5;
  margin-bottom: 6px;
}

.skill-tools {
  display: flex;
  gap: 4px;
  flex-wrap: wrap;
}

.tool-tag {
  font-size: 10px;
}

.skill-invoke {
  border-top: 1px solid var(--el-border-color-lighter);
  padding-top: 12px;
}

.skill-invoke h4 {
  margin: 0 0 6px;
  font-size: 14px;
}

.invoke-desc {
  font-size: 12px;
  color: var(--el-text-color-secondary);
  margin: 0 0 8px;
}

.invoke-input {
  margin-bottom: 8px;
}

.invoke-btn {
  width: 100%;
}
</style>