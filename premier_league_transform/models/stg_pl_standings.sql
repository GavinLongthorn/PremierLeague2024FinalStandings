WITH source_data AS (
    SELECT * FROM {{ source('my_source', 'stg_pl_standings') }}
)

SELECT position, team, pts
FROM source_data