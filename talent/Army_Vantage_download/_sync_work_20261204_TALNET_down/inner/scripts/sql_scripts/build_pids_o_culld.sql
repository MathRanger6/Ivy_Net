-- This script creates a new table `pids_o_culld`
-- It contains all `pid_pde` values in `pids_o` that are NOT in `ref_cull_pids`
-- It takes approximately 1 second to run with indexing.

-- Step 1: Drop the output table if it already exists
drop table if exists pids_o_culld cascade;

-- Step 2: Create the new table using the EXCEPT method
-- This efficiently subtracts the set of culled pids from the original set
create table pids_o_culld as 
select pid_pde from pids_o
except
select pid_pde from ref_cull_pids;

-- Step 3 (Optional but recommended): Create an index on the result for faster downstream queries
create index idx_pid_pde_on_pids_o_culld on pids_o_culld(pid_pde);