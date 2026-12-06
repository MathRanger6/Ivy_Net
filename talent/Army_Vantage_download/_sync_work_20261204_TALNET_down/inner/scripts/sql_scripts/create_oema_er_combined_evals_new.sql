-- Step 1 Generate the column names as a comma-separated string
select string_agg(column_name, ', ')
into new_column_names
from information_schema.columns
where table_name = 'compare_er_ofc_nco_combined';

-- Step 2 Build the dynamic SQL query to create the new table
DO $$

BEGIN
	EXECUTE 'CREATE TABLE oema_er_combined_evals as	SELECT '|| new_column_names ||'FROM study_talent_net.oema_er_ofc_eval_rpt
	FULL OUTER JOIN study_talent_net.oema_er_nco_eval_rpt on 1 = 0';
END $$;


