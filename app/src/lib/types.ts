// src/types.ts

type SexType = 'Female' | 'Male' | 'Other' | 'Unknown';

export interface DrugFatality {
	fatality_id: number; // Auto-incrementing IDs in SQL are usually numbers
	age: number | null; // int allows null
	race_name: string | null;
	ethnicity_name: string | null;
	sex: SexType | null; // Explicitly defined Enum with default null
}

export interface Substance {
	substance_id: number; // INT UNSIGNED (Auto Increment)
	substance_name: string; // VARCHAR(120)
}

export interface FatalitySubstance {
	fatality_id: number; // INT UNSIGNED (Foreign Key)
	substance_id: number; // INT UNSIGNED (Foreign Key)
	substance_name: string;
}

export interface FatalityLocation {
	fatality_id: number; // INT UNSIGNED, Primary Key
	residence_city_name: string | null;
	injury_city_name: string | null;
	death_city_name: string | null;
}
