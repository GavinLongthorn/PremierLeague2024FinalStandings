
  
    

  create  table "airflow"."public"."stg_pl_standings__dbt_tmp"
  
  
    as
  
  (
    WITH source_data AS (
    SELECT * FROM "airflow"."public"."stg_pl_standings"
)

SELECT *
FROM source_data
  );
  