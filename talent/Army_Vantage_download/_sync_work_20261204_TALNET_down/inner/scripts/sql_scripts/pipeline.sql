-- This pipeline does the following:
	-- builds a list of officer pids from the master table
	-- builds a ref_cull_mos table of bad mos values
DO $$
BEGIN
	RAISE NOTICE '[%] BEGINNING THE master_ref_culld AND master_pde_ref_culld CREATION PIPELINE...', get_fmt_ts();
	-- BUILD_PIDS_O ----------------------------------------------------------------------------------------
	-- This script filters valid officer records and creates a deduplicated, indexed list of pid_pde values.
	-- Estimated runtime: approximately XX minutes with indexing.

	-- Step 1: Drop the temporary working table if it already exists
	RAISE NOTICE '[%] Step 1: Dropping the temporary work_pids_o table if it exists...', get_fmt_ts();
	DROP TABLE IF EXISTS study_talent_net_shared.work_pids_o;

	-- Step 2: Create a working table of valid officer PID_PDEs from the master personnel view
	-- Criteria:
	--   - PID_PDE is not null
	--   - RANK_GRP_PDE is either 'OJ' (junior officers) or 'OS' (senior officers)
	--   - PID_PDE does not start with 'BAD' (filters out known invalid records)
	-- Results are ordered by PID_PDE to improve sort performance in downstream steps
	RAISE NOTICE '[%] Step 2: Creating the temporary work_pids_o table...', get_fmt_ts();
	CREATE TABLE study_talent_net_shared.work_pids_o AS 
		SELECT DISTINCT pid_pde 
		FROM study_talent_net.mv_fouo_uz_master_ad_army_v3a mastery
		WHERE pid_pde IS NOT NULL
		  AND rank_grp_pde IN ('OJ', 'OS')
		  AND SUBSTR(pid_pde, 1, 3) NOT LIKE 'BAD%'
	ORDER BY pid_pde;

	-- Step 3: Drop the existing `pids_o` table if it exists
	RAISE NOTICE '[%] Step 3: Dropping the existing pids_o table if it exists...', get_fmt_ts();
	DROP TABLE IF EXISTS study_talent_net_shared.pids_o CASCADE;

	-- Step 4: Create a new deduplicated table of valid officer PID_PDEs
	RAISE NOTICE '[%] Step 4: Creating the new pids_o table...', get_fmt_ts();
	CREATE TABLE study_talent_net_shared.pids_o AS 
		SELECT DISTINCT pid_pde 
		FROM study_talent_net_shared.work_pids_o;

	-- Step 5: Drop the temporary working table
	RAISE NOTICE '[%] Step 5: Dropping the temporary work_pids_o table...', get_fmt_ts();
	DROP TABLE study_talent_net_shared.work_pids_o CASCADE;

	-- Step 6: Create an index on the final pids_o table to speed up future joins or lookups
	RAISE NOTICE '[%] Step 6: Create a pid_pde index on the final pids_o table to speed up future joins or lookups...', get_fmt_ts();
	CREATE INDEX idx_pid_pde_on_pids_o ON study_talent_net_shared.pids_o(pid_pde);

	-- BUILD_REF_CULL_MOS ----------------------------------------------------------------------------------
	-- This script builds and populates the 'ref_cull_mos' 
	-- reference table with MOS codes that are undesireable
	-- for downstream analysis to filter the master dataframes
	RAISE NOTICE '[%] Step 7: Utilizing the existing ref_cull_mos table...', get_fmt_ts();
	-- Step 7: Drop the existing ref_cull_pids table if it exists
	-- RAISE NOTICE '[%] Step 7: Dropping the existing ref_cull_mos table if it exists...', get_fmt_ts();
	-- DROP TABLE IF EXISTS study_talent_net_shared.ref_cull_mos;

	-- CREATE TABLE study_talent_net_shared.ref_cull_mos (pri_svc_occ_cd varchar(10));

	-- COPY study_talent_net_shared.ref_cull_mos(pri_svc_occ_cd)
	-- 	FROM '/winbucket_link/MOSCULL.csv'
	-- 		with (FORMAT csv, HEADER true);

	-- CREATE INDEX idx_pri_svc_occ_cd ON study_talent_net_shared.ref_cull_mos(pri_svc_occ_cd);

	-- BUILD_REF_CULL_PIDS ---------------------------------------------------------------------------------
	-- This script identifies and stores a list of "bad" pid_pde values 
	-- based on forbidden MOS codes defined in study_talent_net_shared.ref_cull_mos.
	-- It takes approximately 51 seconds to run with indexing.

	-- Step 8: Drop existing index and table to start fresh
	RAISE NOTICE '[%] Step 8: Dropping the existing ref_cull_pids table if it exists...', get_fmt_ts();
	DROP TABLE IF EXISTS study_talent_net_shared.ref_cull_pids CASCADE;

	-- Step 9: Create a working table of pid_pde values that match forbidden MOS codes
	-- Filters:
	--   - Joins with pids_o to limit to valid officer records
	--   - Only includes rows where the first 3 characters of pri_svc_occ_cd 
	--     match one of the values in ref_cull_mos
	RAISE NOTICE '[%] Step 9: Creating the temporary working_cull_pids table...', get_fmt_ts();
	CREATE TABLE study_talent_net_shared.working_cull_pids AS 
		SELECT mastery.pid_pde 
			FROM study_talent_net.mv_fouo_uz_master_ad_army_v3a mastery
			JOIN study_talent_net_shared.pids_o pido on mastery.pid_pde = pido.pid_pde
		WHERE substr(pri_svc_occ_cd, 1, 3) IN (SELECT * FROM study_talent_net_shared.ref_cull_mos)
	ORDER BY pid_pde;

	-- Step 10: Create an index on the working table to accelerate deduplication and joins
	RAISE NOTICE '[%] Step 10: Creating a pid_pde index on working_cull_pids to accelerate deduplication and joins...', get_fmt_ts();
	CREATE INDEX idx_pid_pde_on_working_cull_pids ON study_talent_net_shared.working_cull_pids(pid_pde);

	-- Step 11: Create the final deduplicated list of culled pid_pde values
	RAISE NOTICE '[%] Step 11: Creating new table ref_cull_pids...', get_fmt_ts();
	CREATE TABLE study_talent_net_shared.ref_cull_pids AS 
		SELECT DISTINCT pid_pde 
		FROM study_talent_net_shared.working_cull_pids;

	-- Step 12: Index the final culled list for faster use downstream
	RAISE NOTICE '[%] Step 12: Creating a pid_pde index on ref_cull_pids for faster use downstream...', get_fmt_ts();
	CREATE INDEX idx_pid_pde_on_ref_cull_pids ON study_talent_net_shared.ref_cull_pids(pid_pde);

	-- Step 13: Drop the temporary working table to clean up
	RAISE NOTICE '[%] Step 13: Dropping the temporary working_cull_pids table...', get_fmt_ts();
	DROP TABLE IF EXISTS study_talent_net_shared.working_cull_pids CASCADE;


	-- BUILD_PIDS_O_CULLD ----------------------------------------------------------------------------------
	-- This script creates a new table `pids_o_culld`
	-- It contains all `pid_pde` values in `pids_o` that are NOT in `ref_cull_pids`
	-- It takes approximately 1 second to run with indexing.

	-- Step 14: Drop the output table if it already exists
	RAISE NOTICE '[%] Step 14: Dropping the table pids_o_culld if it exists...', get_fmt_ts();
	DROP TABLE IF EXISTS study_talent_net_shared.pids_o_culld CASCADE;

	-- Step 15: Create the new table using the EXCEPT method
	-- This efficiently subtracts the set of culled pids from the original set
	RAISE NOTICE '[%] Step 15: Creating new table ref_cull_pids using the EXCEPT method...', get_fmt_ts();
	CREATE TABLE study_talent_net_shared.pids_o_culld AS 
		SELECT pid_pde FROM study_talent_net_shared.pids_o
		EXCEPT
		SELECT pid_pde FROM study_talent_net_shared.ref_cull_pids;

	-- Step 16 (Optional but recommended): Create an index on the result for faster downstream queries
	RAISE NOTICE '[%] Step 16: Creating a pid_pde index on ref_cull_pids for faster downstream queries...', get_fmt_ts();
	CREATE INDEX idx_pid_pde_on_pids_o_culld ON study_talent_net_shared.pids_o_culld(pid_pde);

	-- CREATE_MASTER_REF_CULLD -----------------------------------------------------------------------------
	-- Step 17: Drop the existing master_ref_culld table if it exists
	RAISE NOTICE '[%] Step 17: Dropping the table master_ref_culld if it exists...', get_fmt_ts();
	DROP TABLE IF EXISTS study_talent_net_shared.master_ref_culld;

	-- Step 18: Create the terminal product master_ref_culld table
	RAISE NOTICE '[%] Step 18: Creating the terminal product master_ref_culld table...', get_fmt_ts();
	CREATE TABLE study_talent_net_shared.master_ref_culld AS SELECT * FROM 
		study_talent_net.mv_fouo_uz_master_ad_army_v3a
		WHERE pid_pde IN (SELECT pid_pde FROM study_talent_net_shared.pids_o_culld);

	-- Step 19: Create pid_pde, rank_pde, ppln_pgrd_eff_dt, and asg_uic indexes on the final 
	--           master_ref_cullds_o table to speed up future joins or lookups...
	RAISE NOTICE '[%] Step 19: Creating pid_pde, rank_pde, ppln_pgrd_eff_dt, and asg_uic indexes on the final 
	master_ref_cullds_o table to speed up future joins or lookups......', get_fmt_ts();
	CREATE INDEX idx_pid_pde_on_master_ref_culld on study_talent_net_shared.master_ref_culld(pid_pde);
	CREATE INDEX idx_rank_pde_on_master_ref_culld on study_talent_net_shared.master_ref_culld(rank_pde);
	CREATE INDEX idx_ppln_pgrd_eff_dt_on_master_ref_culld on study_talent_net_shared.master_ref_culld(ppln_pgrd_eff_dt);
	CREATE INDEX idx_asg_uic_on_master_ref_culld on study_talent_net_shared.master_ref_culld(asg_uic);

	-- CREATE_MASTER_PDE_REF_CULLD -----------------------------------------------------------------------------
	RAISE NOTICE '[%] Step 20: Dropping the table master_ref_culld if it exists...', get_fmt_ts();
	DROP TABLE IF EXISTS study_talent_net_shared.master_pde_ref_culld;

	-- Step 21: Create the terminal product master_ref_culld table
	RAISE NOTICE '[%] Step 21: Creating the terminal product master_ref_culld table...', get_fmt_ts();
	CREATE TABLE study_talent_net_shared.master_pde_ref_culld AS SELECT * FROM 
	study_talent_net.mv_master_ad_army_qtr_v3a
		WHERE pid_pde IN (SELECT pid_pde FROM study_talent_net_shared.pids_o_culld);

	-- Step 22: Create pid_pde, rank_pde, ppln_pgrd_eff_dt, and asg_uic_pde indexes on the final 
	--           master_ref_cullds_o table to speed up future joins or lookups...
	RAISE NOTICE '[%] Step 22: Creating pid_pde, rank_pde, ppln_pgrd_eff_dt, and asg_uic_pde indexes on the final 
	master_pde_ref_cullds_o table to speed up future joins or lookups......', get_fmt_ts();
	CREATE INDEX idx_pid_pde_on_master_pde_ref_culld ON study_talent_net_shared.master_pde_ref_culld(pid_pde);
	CREATE INDEX idx_rank_pde_on_master_pde_ref_culld ON study_talent_net_shared.master_pde_ref_culld(rank_pde);
	CREATE INDEX idx_ppln_pgrd_eff_dt_on_master_pde_ref_culld ON study_talent_net_shared.master_pde_ref_culld(ppln_pgrd_eff_dt);
	CREATE INDEX idx_asg_uic_pde_on_master_pde_ref_culld ON study_talent_net_shared.master_pde_ref_culld(asg_uic_pde);
END;
$$;







