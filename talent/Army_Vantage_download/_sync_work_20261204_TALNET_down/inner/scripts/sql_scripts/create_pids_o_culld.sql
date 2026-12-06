-- This script will create a new table pids_o_culld
-- by selecting all pid_pde's in pids_o that are NOT 
-- in ref_cull_pids using a left join
drop table if exists pids_o_culld cascade;

/* create table pids_o_culld as 
select o.pid_pde from pids_o o
	left join ref_cull_pids c on o.pid_pde = c.pid_pde
	where c.pid_pde is null; */
	
-- Or alternately using the except command
create table pids_o_culld as 
select pid_pde from pids_o_trash
except
select pid_pde from ref_cull_pids;

--create index idx_pid_pde_on_pids_o_culld on pids_o_culld(pid_pde);
