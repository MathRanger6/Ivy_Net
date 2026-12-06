-- Now lets create a table where we scrub all pid_pde's inthe ees_person and the ees_role
-- against the pids in  pids_o to create a table called  good_ees_evals_from_pids_o


create table good_ees_evals_from_pids_o as 
select distinct eval_id from

from (select eval_id from study_talent_net.oema_ees_evaluation where pid_pde_rated_officer is not null
	 union
	 select eval_id from study_talent_net.oema_ees_performance where pid_pde_rated_officer is not null
	 union
	 select eval_id from study_talent_net.oema_ees_performance_metric where pid_pde_rated_officer is not null)
 as combined_data;