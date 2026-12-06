drop table if exists pids_o_all;

create table pids_o_all as select distinct pid_pde
	from study_talent_net.mv_fouo_uz_master_ad_army_v3a
	where paygrade_grp_pde = 'OJ' or paygrade_grp_pde = 'OS';
	
drop table if exists pids_o_oer;

create table pids_o_oer as 
	select distinct pid_pde
	from study_talent_net.mv_fouo_uz_master_ad_army_v3a
	