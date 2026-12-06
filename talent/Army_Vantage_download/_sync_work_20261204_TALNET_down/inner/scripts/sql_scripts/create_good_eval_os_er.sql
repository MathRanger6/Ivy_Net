drop table if exists good_eval_os_er;

create table good_eval_os_er as
	select distinct pid_pde from study_talent_net.oema_ees_role
	where pid_pde in (
		select distinct pid_pde from study_talent_net.oema_ees_person
 		where pid_pde in (
			select * from pids_o
			)
		)
