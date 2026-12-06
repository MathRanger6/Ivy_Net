drop table if exists uics_master_d_pde;

create table uics_master_d_pde as 
select distinct asg_uic_pde from master_d_pde;