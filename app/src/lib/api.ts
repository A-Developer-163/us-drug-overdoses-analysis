import type { DrugFatality } from './types';

export interface ApiSuccess<T> {
	success: true;
	data: T;
}

export interface ApiFailure {
	success: false;
	message: string;
}

export type Guard<T> = (val: unknown) => val is T;

export async function api<T = unknown>(
	input: RequestInfo,
	init?: RequestInit,
	guard?: Guard<T>
): Promise<T> {
	const response = await fetch(input, {
		headers: {
			'Content-Type': 'application/json',
			...(init?.headers ?? {})
		},
		...init
	});

	if (!response.ok) {
		const errPayload = await tryParseJson(response);
		const message = extractMessage(errPayload) ?? response.statusText;
		throw new Error(message);
	}

	if (response.status === 204) {
		return undefined as unknown as T;
	}

	const raw: unknown = await response.clone().json();

	if (isApiSuccess<T>(raw)) {
		const { data } = raw;

		if (guard && !guard(data)) {
			throw new Error('Response payload failed runtime type-check');
		}

		return data;
	}

	const message = extractMessage(raw) ?? 'Unrecognised API response';
	throw new Error(message);
}

function isApiSuccess<T>(val: unknown): val is ApiSuccess<T> {
	return isObject(val) && (val as Record<string, unknown>).success === true && 'data' in val;
}

async function tryParseJson(res: Response): Promise<unknown> {
	try {
		return await res.clone().json();
	} catch {
		try {
			return await res.text();
		} catch {
			return undefined;
		}
	}
}

function extractMessage(payload: unknown): string | undefined {
	if (typeof payload === 'string') {
		return payload;
	}

	if (!isObject(payload)) {
		return undefined;
	}

	if ('message' in payload && typeof payload.message === 'string') {
		return payload.message;
	}

	if ('error' in payload && isObject(payload.error) && 'message' in payload.error) {
		const msg = payload.error.message;
		if (typeof msg === 'string') return msg;
	}

	return undefined;
}

function isObject(v: unknown): v is Record<string, unknown> {
	return typeof v === 'object' && v !== null;
}

export function isDrugFatality(val: unknown): val is DrugFatality {
	if (!isObject(val)) return false;

	const requiredKeys: (keyof DrugFatality)[] = ['fatality_id'];
	for (const key of requiredKeys) {
		if (!(key in val)) return false;
	}

	if (typeof val.fatality_id !== 'number') return false;

	return true;
}

export function isDrugFatalityArray(val: unknown): val is DrugFatality[] {
	return Array.isArray(val) && val.every(isDrugFatality);
}

export const fetchFatalities = (): Promise<DrugFatality[]> =>
	api<DrugFatality[]>('/api/v1/fatalities/', undefined, isDrugFatalityArray);

export const fetchFatality = (id: string | number): Promise<DrugFatality> =>
	api<DrugFatality>(`/api/v1/fatalities/${id}`, undefined, isDrugFatality);

export type { DrugFatality };
