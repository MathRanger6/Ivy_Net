drop table if exists trashy_steps;
create table trashy_steps as 
select pid_pde from study_talent_net.mv_fouo_uz_master_ad_army_v3a
WHERE (PID_PDE IS NOT NULL)
	AND 
	(RANK_GRP_PDE = 'OJ' OR RANK_GRP_PDE = 'OS')
	AND
	(SUBSTR(PID_PDE,1,3) NOT LIKE 'BAD%')
order by pid_pde;
	
create index idx_pid_pde_on_trashy_steps on trashy_steps(pid_pde);

drop table if exists pids_o cascade;
create table pids_o as select distinct on pid_pde from trashy_steps;

drop table trashy_steps;