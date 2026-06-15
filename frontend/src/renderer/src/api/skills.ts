import request from './request'

const BASE = '/api/skills'

export function listSkills(category?: string) {
  return request.get(BASE, { params: { category } })
}

export function getSkillDetail(skillName: string) {
  return request.get(`${BASE}/${skillName}`)
}

export function listSkillCategories() {
  return request.get(`${BASE}/categories`)
}

export function invokeSkill(
  skillName: string,
  projectId: number,
  userPrompt?: string,
  cardId?: number
) {
  return request.post(`${BASE}/${skillName}/invoke`, null, {
    params: { project_id: projectId, user_prompt: userPrompt, card_id: cardId },
  })
}