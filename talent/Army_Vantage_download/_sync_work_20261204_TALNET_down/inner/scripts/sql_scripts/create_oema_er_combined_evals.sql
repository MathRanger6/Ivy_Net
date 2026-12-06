
-- Step 1 Generate the column names as a comma-separated string
-- select string_agg(combined_columns, ', ')
-- into new_column_names
-- from compare_er_ofc_nco;

-- -- Step 2 Build the dynamic SQL query to create the new table
-- execute format('create table oema_er_combined_evals as
-- 		select %s from study_talent_net_net.oema_er_ofc_eval_rpt
-- 		union all 
-- 		select %c from study_talent_net_net.oema_er_nco_eval_rpt',
-- 		new_column_names, new_column_names);

-- create table oema_er_combined_evals as
-- select * from study_talent_net.oema_er_ofc_eval_rpt
-- union all 
-- select * from study_talent_net.oema_er_nco_eval_rpt


-- Step 2 Build the dynamic SQL query to create the new table
-- execute format('create table oema_er_combined_evals as
			   -- select ofc.*, nco.*
			   -- from study_talent_net.oema_er_ofc_eval_rpt as ofc
			   -- full outer join study_talent_net.oema_er_nco_eval_rpt as nco
			   -- on 1 = 0;');
			   
-- Step 3 Add the columns unique to OFC
-- EXECUTE format('alter table oema_er_combined_evals
				-- add column if not exists %s',
				-- (select string_agg(column_name, ' ')
				-- from information_schema.columns
				-- where table_name = 'study_talent_net.oema_er_ofc_eval_rpt'
				-- and not exists (select 1 from information_schema.columns where
					-- table_name = 'study_talent_net.oema_er_nco_eval_rpt'
				-- and column_name = study_talent_net.oema_er_ofc_eval_rpt.column_name)));

-- Step 4 Add the columns unique to NCO
-- EXECUTE format('alter table oema_er_combined_evals
				-- add column if not exists %s',
				-- (select string_agg(column_name, ' ')
				-- from information_schema.columns
				-- where table_name = 'study_talent_net.oema_er_nco_eval_rpt'
				-- and not exists (select 1 from information_schema.columns where
					-- table_name = 'study_talent_net.oema_er_ofc_eval_rpt'
				-- and column_name = study_talent_net.oema_er_nco_eval_rpt.column_name)));
				
-- Step 2 Build the dynamic SQL query to create the new table
-- create table oema_er_combined_evals as
-- select ofc.*, nco.*
-- from study_talent_net.oema_er_ofc_eval_rpt as ofc
-- full outer join study_talent_net.oema_er_nco_eval_rpt as nco on 1 = 0;

-- Step 3 Add the columns unique to OFC
-- alter table oema_er_combined_evals
-- add column if not exists 
	-- (select string_agg(column_name, ' ') from information_schema.columns
	-- where table_name = 'study_talent_net.oema_er_ofc_eval_rpt'
	-- and not exists (select 1 from information_schema.columns 
					-- where table_name = 'study_talent_net.oema_er_nco_eval_rpt'
					-- and column_name = study_talent_net.oema_er_ofc_eval_rpt.column_name));

-- Step 4 Add the columns unique to NCO
-- alter table oema_er_combined_evals
-- add column if not exists 
	-- (select string_agg(column_name, ' ') from information_schema.columns
	-- where table_name = 'study_talent_net.oema_er_nco_eval_rpt'
	-- and not exists (select 1 from information_schema.columns 
					-- where table_name = 'study_talent_net.oema_er_ofc_eval_rpt'
					-- and column_name = study_talent_net.oema_er_nco_eval_rpt.column_name));


-- Step 3 Add the columns unique to OFC
-- do $$
-- declare
	-- column_name text;
-- begin
	-- for column_name in 
		-- select column_name 
		-- from information_schema.columns
		-- where table_name = 'study_talent_net.oema_er_ofc_eval_rpt'
		-- and not exists (
			-- select 1 
			-- from information_schema.columns 
			-- where table_name = 'study_talent_net.oema_er_nco_eval_rpt'
			-- and column_name = study_talent_net.oema_er_ofc_eval_rpt.column_name
		-- )
	-- loop
		-- execute 'alter table oema_er_combined_evals add column if not exists ' || quote_ident(column_name);
	-- end loop;
-- end $$;

-- -- Step 4 Add the columns unique to NCO
-- do $$
-- declare
	-- column_name text;
-- begin
	-- for column_name in 
		-- select column_name 
		-- from information_schema.columns
		-- where table_name = 'study_talent_net.oema_er_nco_eval_rpt'
		-- and not exists (
			-- select 1 
			-- from information_schema.columns 
			-- where table_name = 'study_talent_net.oema_er_ofc_eval_rpt'
			-- and column_name = study_talent_net.oema_er_nco_eval_rpt.column_name
		-- )
	-- loop
		-- execute 'alter table oema_er_combined_evals add column if not exists ' || quote_ident(column_name);
	-- end loop;
-- end $$;

-- Step 2 Build the dynamic SQL query to create the new table
DO $$
declare
new_column_names text := 'create table oema_er_combined_evals as	select ' || new_column_names || 'from study_talent_net.oema_er_ofc_eval_rpt
	full outer join study_talent_net.oema_er_nco_eval_rpt on 1 = 0'
BEGIN
	EXECUTE ;
END $$;
