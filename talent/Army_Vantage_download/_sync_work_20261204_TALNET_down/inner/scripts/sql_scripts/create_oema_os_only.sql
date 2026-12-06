drop table if exists oema_os_only;

create table oema_os_only as
	
	(select distinct ev.pid_pde_rated_officer as rated_ofcr
	from study_talent_net.oema_ees_evaluation ev
	join study_talent_net.mv_fouo_uz_master_ad_army_v3a master
		on ev.pid_pde_rated_officer = master.pid_pde
	where paygrade_grp_pde in ('OJ','OS'))
	
	union
	
	(select distinct erofc.pid_pde_rated_officer as rated_ofcr
	from study_talent_net.oema_er_ofc_eval_rpt erofc
	join study_talent_net.mv_fouo_uz_master_ad_army_v3a master
		on erofc.pid_pde_rated_officer = master.pid_pde
	where paygrade_grp_pde in ('OJ','OS'))
	
	union
	
	(select distinct ernco.pid_pde_rated_officer as rated_ofcr
	from study_talent_net.oema_er_nco_eval_rpt ernco
	join study_talent_net.mv_fouo_uz_master_ad_army_v3a master
		on ernco.pid_pde_rated_officer = master.pid_pde
	where paygrade_grp_pde in ('OJ','OS'))