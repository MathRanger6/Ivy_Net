-- This script identifies and stores a list of "bad" pid_pde values 
-- based on forbidden MOS codes defined in an_levinec.ref_cull_mos.
-- It takes approximately 51 seconds to run with indexing.

-- Step 1: Drop existing index and table to start fresh
drop index if exists idx_pid_pde_on_ref_cull_pids;
drop table if exists ref_cull_pids cascade;

-- Step 2: Create a working table of pid_pde values that match forbidden MOS codes
-- Filters:
--   - Joins with pids_o to limit to valid officer records
--   - Only includes rows where the first 3 characters of pri_svc_occ_cd 
--     match one of the values in ref_cull_mos
create table working_cull_pids as 
select mastery.pid_pde 
from study_talent_net.mv_fouo_uz_master_ad_army_v3a mastery
join pids_o pido on mastery.pid_pde = pido.pid_pde
where substr(pri_svc_occ_cd, 1, 3) in (select * from an_levinec.ref_cull_mos)
order by pid_pde;

-- Step 3: Create an index on the working table to accelerate deduplication and joins
create index idx_pid_pde_on_working_cull_pids on working_cull_pids(pid_pde);

-- Step 4: Create the final deduplicated list of culled pid_pde values
create table ref_cull_pids as 
select distinct pid_pde 
from working_cull_pids;

-- Step 5: Index the final culled list for faster use downstream
create index idx_pid_pde_on_ref_cull_pids on ref_cull_pids(pid_pde);

-- Step 6: Drop the temporary working table to clean up
drop table if exists working_cull_pids cascade;
