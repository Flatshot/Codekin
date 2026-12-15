**CodeKin data dictionary**



**Purpose**: staging data for the ICD-9-CM to ICD-10-CM medical demo and accuracy scorecard.

Database: Supabase PostgreSQL, public schema.

Last updated: 15 December 2026.



**Conventions** (all tables)

\---Codes are stored without decimal points, as published by CMS. For example, 001.0 is stored as 0010. When displaying codes, the decimal goes after the 3rd character (after the 4th for E codes).



\---Codes are text, never numbers, so leading zeros are kept.



\---All source data is public CMS data. It contains no patient data and no licensed code sets.

Raw files are kept in data/raw/ and aren't committed to Git.



\------------------------------------------------------------------------------

Table 1: ICD\_9\_stage

\------------------------------------------------------------------------------

**source**: CMS ICD-9-CM version 32 (FY2015, the final release)

**rows**: 14,567

**primary ke**y: code

**Column**:

1: code **type**: varchar **meaning**: ICD-9-CM diagnosis code. **notes**: 3-5 characters

2\. description **type**: varchar **meaning**: long title **notes**: up to 222 characters, never blank



\------------------------------------------------------------------------------

Table 2: ICD\_10\_stage

\------------------------------------------------------------------------------

**source**: CMS FY2018 ICD-10-CM (the latest version supported by the GEM crosswalk)

**rows**: 71,704

**primary key**: code

**Column**:

1. code **type**: text **meaning**: ICD-10-CM billable code **notes**: 3-7 characters, billable codes only headers are excluded.
2. description **type**: text **meaning**: long title **notes**: up to 228 characters, never blank



\------------------------------------------------------------------------------

Table 3: ICD\_9\_to\_10

\------------------------------------------------------------------------------

**source**: CMS 2018 GEMs

**rows**: 24,860

**primary key**: id

**Column**:

1. id **type**: int8 **meaning**: row number in file order **notes**: used only for loading, do not join on it
2. icd9\_code **type**: text **meaning**: source code
3. icd10\_code **type**: text **meaning**: mapped target code **notes**: Null on 422 rows with no equivalent. (NoDx in the CMS file)
4. flags **type**: int8 **meaning**: the CMS five-digit flag string **notes**: stored as a number; the following columns are expanded based on this one.
5. approximate **type**: int8 **meaning**: 1 = not an exact equivalent **notes**: 83% of the pairs are approximate
6. no\_map **type**: int8 **meaning**: no equivalent exists **notes**: 422 rows
7. combination **type**: int8 **meaning**: this code is part of a multi-code combination notes: 2,338 rows
8. scenario **type**: int8 **meaning**: which combo option (0= none) **notes**: values 0-6
9. choice\_list **type**: int8 **meaning**: which slot in the combination **notes**: values 0-3



\------------------------------------------------------------------------------

Table 4: ICD\_10\_to\_9

\------------------------------------------------------------------------------

**source**: CMS 2018 GEMs

**rows**: 81,593

**primary key**: id

**Column**

1. id **type**: int8 **meaning**: row number in file order **notes**: used only for loading, do not join on it
2. icd10\_code **type**: text **meaning**: mapped target code **notes**: Null on 422 rows with no equivalent. (NoDx in the CMS file)
3. icd9\_code **type**: text **meaning**: source code
4. flags **type**: int8 **meaning**: the CMS five-digit flag string **notes**: stored as a number; the following columns are expanded based on this one.
5. approximate **type**: int8 **meaning**: 1 = not an exact equivalent **notes**: 83% of the pairs are approximate
6. no\_map **type**: int8 **meaning**: no equivalent exists **notes**: 422 rows
7. combination **type**: int8 **meaning**: this code is part of a multi-code combination notes: 2,338 rows
8. scenario **type**: int8 **meaning**: which combo option (0= none) **notes**: values 0-6
9. choice\_list **type**: int8 **meaning**: which slot in the combination **notes**: values 0-3

