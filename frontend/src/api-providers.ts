import { ApiError } from './api';

export interface ProviderEntry { id: string; kind: 'preset' | 'custom'; name: string; base_url: string; model: string; key_ref: string }
export interface ProvidersSetting { active: string; list: ProviderEntry[] }
export interface ProviderKeys { error: string; where: 'system' | 'file' | null; set: Record<string, boolean>; last4?: Record<string, string> }
export interface ProviderPreset { id: string; name: string; base_url: string; local: boolean }
export interface ProvidersView { providers: ProvidersSetting; assistant: { enabled: boolean }; keys: ProviderKeys; presets: ProviderPreset[] }
export interface ProviderModel { id: string; messages: boolean }
export interface OllamaState { address: string; answers: boolean; model: string; active: boolean }
export interface AssistantTurn { conversation: string | null; text: string; calls: { id: string; command: string }[]; provider: string; model: string }
export interface AssistantCommand { id: string; label: string; group: string; enabled: boolean }

const watchers = new Set<(view: ProvidersView) => void>();
let last: ProvidersView | null = null;

async function call<T>(path: string, method = 'GET', body?: unknown): Promise<T> {
  let res: Response;
  try {
    res = await fetch(path, body === undefined ? { method } : { method, headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) });
  } catch {
    throw new ApiError('The engine is not reachable', 0);
  }
  const said = (await res.json().catch(() => ({}))) as { detail?: unknown; code?: unknown };
  if (!res.ok) throw new ApiError(typeof said.detail === 'string' && said.detail ? said.detail : `${res.status} ${res.statusText}`.trim(), res.status, typeof said.code === 'string' ? said.code : '');
  return said as T;
}

function keep(view: ProvidersView): ProvidersView {
  last = view;
  for (const fn of watchers) fn(view);
  return view;
}

export const loadProviders = async (): Promise<ProvidersView> => keep(await call<ProvidersView>('/api/providers'));
export const saveProviders = async (body: { providers?: ProvidersSetting; assistant?: { enabled: boolean } }): Promise<ProvidersView> => keep(await call<ProvidersView>('/api/providers', 'PUT', body));
export const setProviderKey = async (id: string, key: string): Promise<ProvidersView> => keep(await call<ProvidersView>('/api/providers/key', 'POST', { id, key }));
export const listProviderModels = async (id: string): Promise<ProviderModel[]> => (await call<{ models: ProviderModel[] }>('/api/providers/models', 'POST', { id })).models;
export const ollamaState = (): Promise<OllamaState> => call<OllamaState>('/api/providers/ollama');

export const activeProvider = (view: ProvidersView): ProviderEntry | undefined => view.providers.list.find((p) => p.id === view.providers.active);
export const isLocalProvider = (view: ProvidersView, p: ProviderEntry): boolean => p.kind === 'custom' || view.presets.some((x) => x.id === p.id && x.local);

export function watchProviders(fn: (view: ProvidersView) => void): () => void {
  watchers.add(fn);
  if (last) fn(last);
  else void loadProviders().catch(() => undefined);
  return () => { watchers.delete(fn); };
}

export const askAssistant = (question: string, commands: AssistantCommand[]): Promise<AssistantTurn> => call('/api/assistant/ask', 'POST', { question, commands });
export const answerAssistant = (conversation: string, results: { id: string; text: string }[]): Promise<AssistantTurn> => call('/api/assistant/answer', 'POST', { conversation, results });
