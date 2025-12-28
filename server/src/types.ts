// src/types.ts
import { RowDataPacket } from 'mysql2';
type SexType = "Female" | "Male";

export interface DrugFatality extends RowDataPacket {
  fatality_id: number; // Auto-incrementing IDs in SQL are usually numbers
  age: number | null;  // int allows null
  race_id: number | null;
  ethnicity_id: number | null;
  sex: SexType | null; // Explicitly defined Enum with default null
}

export interface User extends RowDataPacket {
  id: number;
  username: string;
  email: string;
  created_at: Date;
}
