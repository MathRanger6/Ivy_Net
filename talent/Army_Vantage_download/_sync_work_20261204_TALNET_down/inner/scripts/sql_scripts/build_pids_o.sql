-- This script filters valid officer records and creates a deduplicated, indexed list of pid_pde values.
-- Estimated runtime: approximately XX minutes with indexing.

-- Step 1: Drop the temporary working table if it already exists
DROP TABLE IF EXISTS work_pids_o;

-- Step 2: Create a working table of valid officer PID_PDEs from the master personnel view
-- Criteria:
--   - PID_PDE is not null
--   - RANK_GRP_PDE is either 'OJ' (junior officers) or 'OS' (senior officers)
--   - PID_PDE does not start with 'BAD' (filters out known invalid records)
-- Results are ordered by PID_PDE to improve sort performance in downstream steps
CREATE TABLE work_pids_o as 
SELECT pid_pde 
from study_talent_net.mv_fouo_uz_master_ad_army_v3a
WHERE pid_pde IS NOT NULL
  AND rank_grp_pde IN ('OJ', 'OS')
  AND SUBSTR(pid_pde, 1, 3) NOT LIKE 'BAD%'
ORDER BY pid_pde;

-- Step 3: Drop the existing `pids_o` table if it exists
DROP TABLE IF EXISTS pids_o CASCADE;

-- Step 4: Create a new deduplicated table of valid officer PID_PDEs
CREATE TABLE pids_o AS 
SELECT DISTINCT pid_pde 
FROM work_pids_o;

-- Step 5: Drop the temporary working table
DROP TABLE work_pids_o CASCADE;

-- Step 6: Create an index on the final `pids_o` table to speed up future joins or lookups
CREATE INDEX idx_pid_pde_on_pids_o ON pids_o(pid_pde);
