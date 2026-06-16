import request from './request'

export function listSkills(category?: string) {
  return request.get('/skills', { category })
}

export function getSkillDetail(skillName: string) {
  return request.get(`/skills/${skillName}`)
}

export function listSkillCategories() {
  return request.get('/skills/categories')
}

export function invokeSkill(
  skillName: string,
  projectId: number,
  userPrompt?: string,
  cardId?: number
) {
  return request.post(`/skills/${skillName}/invoke?project_id=${projectId}&user_prompt=${encodeURIComponent(userPrompt || '')}&card_id=${cardId || ''}`)
}
