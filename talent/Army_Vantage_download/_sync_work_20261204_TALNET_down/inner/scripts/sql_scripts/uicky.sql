drop table if exists uicky;

create table uicky as
select * from (
				select distinct u.asg_uic, qtr.asg_uic_pde from study_talent_net.mv_fouo_uz_master_ad_army_v3a u
				inner join (select pid_pde, snpsht_dt, asg_uic_pde
							  from study_talent_net.mv_master_ad_army_qtr_v3a  
							  where pid_pde in (select pid_pde from pids_o) ) as qtr
					  using(pid_pde, snpsht_dt) ) uu
left join pde_lookup.lkup_fms_drrs_merged lk
	on uu.asg_uic_pde = lk.uic_pde
	order by uic_pde