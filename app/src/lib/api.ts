/* src/lib/api.ts ----------------------------------------------------------- */

/* ----------------------------------------------------------------------
 *  1️⃣  RESPONSE ENVELOPE (what the Express backend always returns)
 * ---------------------------------------------------------------------- */

export interface ApiSuccess<T> {
	success: true;
	data: T;
}
export interface ApiFailure {
	success: false;
	message: string;
}

/* ----------------------------------------------------------------------
 *  2️⃣  GENERIC “type‑guard” helper
 * ---------------------------------------------------------------------- */
export type Guard<T> = (val: unknown) => val is T;

/* ----------------------------------------------------------------------
 *  3️⃣  Domain type – import from wherever you keep your shared types.
 * ---------------------------------------------------------------------- */
import type { DrugFatality } from './types'; // ← adjust if you keep it elsewhere

/* ----------------------------------------------------------------------
 *  4️⃣  Core fetch helper
 *
 *  • Generic `T` defaults to `unknown`. If you don’t care about the shape,
 *    you can call `api('/url')` without a type argument.
 *  • On success it returns ONLY the `data` field (no envelope).
 *  • On any error (HTTP non‑2xx or `{ success:false,… }`) it throws a plain
 *    `Error` whose message is extracted from the server payload.
 *  • Optional `Guard<T>` lets you validate the payload at runtime.
 * ---------------------------------------------------------------------- */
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

	/* --------------------------------------------------------------
	 * 5️⃣  HTTP‑level failures (non‑2xx)
	 * -------------------------------------------------------------- */
	if (!response.ok) {
		const errPayload = await tryParseJson(response);
		const message = extractMessage(errPayload) ?? response.statusText;
		throw new Error(message);
	}

	/* --------------------------------------------------------------
	 * 6️⃣  204 No‑Content → treat as `void` / `undefined`
	 * -------------------------------------------------------------- */
	if (response.status === 204) {
		// The caller must have written `api<void>` for this case.
		return undefined as unknown as T;
	}

	/* --------------------------------------------------------------
	 * 7️⃣  Parse the success envelope
	 * -------------------------------------------------------------- */
	const raw: unknown = await response.clone().json();

	if (isApiSuccess<T>(raw)) {
		const { data } = raw;

		// Runtime validation (optional)
		if (guard && !guard(data)) {
			throw new Error('Response payload failed runtime type‑check');
		}

		return data;
	}

	// Not a success envelope → treat it as an error payload.
	const message = extractMessage(raw) ?? 'Unrecognised API response';
	throw new Error(message);
}

/* ----------------------------------------------------------------------
 * 8️⃣  Guard for the success envelope itself
 * ---------------------------------------------------------------------- */
function isApiSuccess<T>(val: unknown): val is ApiSuccess<T> {
	return isObject(val) && (val as Record<string, unknown>).success === true && 'data' in val;
}

/* ----------------------------------------------------------------------
 * 9️⃣  Helper – safely parse JSON, fall back to plain text
 * ---------------------------------------------------------------------- */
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

/* ----------------------------------------------------------------------
 * 10️⃣  Extract a user‑friendly error message from a variety of payloads
 *
 *  Supported shapes:
 *   - string
 *   - { message?: unknown }
 *   - { error?: { message?: unknown } }
 *
 *  Everything else yields `undefined`.
 * ---------------------------------------------------------------------- */
function extractMessage(payload: unknown): string | undefined {
	// 1️⃣ plain string
	if (typeof payload === 'string') {
		return payload;
	}

	// Helper that tells us if something is a plain object.
	const isPlainObj = (v: unknown): v is Record<string, unknown> => isObject(v);

	// 2️⃣ { message?: unknown }
	if (isPlainObj(payload) && 'message' in payload) {
		const msg = payload.message;
		if (typeof msg === 'string') return msg;
	}

	// 3️⃣ { error?: { message?: unknown } }
	if (isPlainObj(payload) && typeof payload.error !== 'undefined') {
		const err = payload.error;
		if (isPlainObj(err) && 'message' in err) {
			const msg = err.message;
			if (typeof msg === 'string') return msg;
		}
	}

	// Nothing we recognise.
	return undefined;
}

/* ----------------------------------------------------------------------
 * 11️⃣  Small, reusable object‑guard (used by the helpers above)
 * ---------------------------------------------------------------------- */
function isObject(v: unknown): v is Record<string, unknown> {
	return typeof v === 'object' && v !== null;
}

/* ----------------------------------------------------------------------
 * 12️⃣  Runtime guards for the `DrugFatality` domain type
 * ---------------------------------------------------------------------- */
export function isDrugFatality(val: unknown): val is DrugFatality {
	if (!isObject(val)) return false;

	// Basic required keys – extend as your schema grows.
	const requiredKeys: (keyof DrugFatality)[] = ['fatality_id']; // add more here
	for (const key of requiredKeys) {
		if (!(key in val)) return false;
	}

	// Example: ensure `fatality_id` is a number.
	if (typeof val.fatality_id !== 'number') return false;

	// Add any additional per‑property checks you need.
	// e.g. if ('drug_name' in val && typeof val.drug_name !== 'string') return false;

	return true;
}

/**
 * Guard for an array of `DrugFatality`.
 */
export function isDrugFatalityArray(val: unknown): val is DrugFatality[] {
	return Array.isArray(val) && val.every(isDrugFatality);
}

/* ----------------------------------------------------------------------
 * 13️⃣  Convenience wrappers that map 1‑to‑1 to your Express routes
 * ---------------------------------------------------------------------- */
export const fetchFatalities = (): Promise<DrugFatality[]> =>
	api<DrugFatality[]>('/api/v1/fatalities/', undefined, isDrugFatalityArray);

export const fetchFatality = (id: string | number): Promise<DrugFatality> =>
	api<DrugFatality>(`/api/v1/fatalities/${id}`, undefined, isDrugFatality);

/* ----------------------------------------------------------------------
 * 14️⃣  Re‑export the domain type so components can import it from one place
 * ---------------------------------------------------------------------- */
export type { DrugFatality };
