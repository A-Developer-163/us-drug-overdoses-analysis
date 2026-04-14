// src/types.ts
import type { RowDataPacket } from "mysql2"
type SexType = "Female" | "Male" | "Other" | "Unknown"

export interface PaginatedResponse<T> {
	data: T[]
	pagination: {
		page: number
		limit: number
		total: number
		totalPages: number
		hasNext: boolean
		hasPrev: boolean
	}
}

export interface DrugFatality extends RowDataPacket {
	fatality_id: number // Auto-incrementing IDs in SQL are usually numbers
	age: number | null // int allows null
	race_name: string | null
	ethnicity_name: string | null
	sex: SexType | null // Explicitly defined Enum with default null
}

export interface Substance extends RowDataPacket {
	substance_id: number // INT UNSIGNED (Auto Increment)
	substance_name: string // VARCHAR(120)
}

export interface FatalitySubstance extends RowDataPacket {
	fatality_id: number // INT UNSIGNED (Foreign Key)
	substance_id: number // INT UNSIGNED (Foreign Key)
	substance_name: string
}

export interface FatalityLocation extends RowDataPacket {
	fatality_id: number // INT UNSIGNED, Primary Key
	residence_city_name: string | null
	injury_city_name: string | null
	death_city_name: string | null
}
