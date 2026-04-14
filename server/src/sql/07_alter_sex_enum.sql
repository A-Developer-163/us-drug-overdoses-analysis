-- Migration: Add 'Other' and 'Unknown' to sex enum
-- Date: 2026-04-14
-- Description: Update sex enum to match TypeScript type definition
-- Related: server/src/types.ts line 3

USE accidental_drug_db;

-- Alter the sex column to include 'Other' and 'Unknown' values
-- This matches the TypeScript SexType: "Female" | "Male" | "Other" | "Unknown"
ALTER TABLE drug_fatalities
MODIFY COLUMN sex ENUM('Female', 'Male', 'Other', 'Unknown') DEFAULT NULL;
