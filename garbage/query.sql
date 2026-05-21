-- SQLite
select 
    id,
    model_provider,
    model_name,
    input_tokens,
    output_tokens,
    total_tokens,
    reasoning_tokens,
    cache_hit_tokens,
    cache_miss_tokens,
    created_at,
    input_string
from llm_usage;
