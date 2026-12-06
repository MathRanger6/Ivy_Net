-- This script takes approximately 14 minutes to run 
-- without the index command
DROP TABLE IF EXISTS PIDS_O cascade;

CREATE TABLE PIDS_O AS
SELECT DISTINCT PID_PDE
FROM STUDY_TALENT_NET.MV_FOUO_UZ_MASTER_AD_ARMY_V3A
WHERE (PID_PDE IS NOT NULL)
	--AND 
	--(RANK_GRP_PDE = 'OJ' OR RANK_GRP_PDE = 'OS')
	--AND
	--(SUBSTR(PID_PDE,1,3) NOT LIKE 'BAD%');
--create index idx_pid_pde_on_pids_o on pids_o(pid_pde);
--SELECT COUNT(PID_PDE) FROM PIDS_O;
;