-- drop table if exists snpsht_pid_duplicates;
-- create table snpsht_pid_duplicates as 
select * from master_d_pde where 
	(pid_pde in (select * from pids_o))
	and
	(pid_pde, snpsht_dt) 
	in (select pid_pde, snpsht_dt
	from master_d_pde
	group by pid_pde, snpsht_dt
	having count(*) > 1 );