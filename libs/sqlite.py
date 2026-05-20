import sqlite3
from datetime import datetime
from pprint import pprint

class LlmUsageRepository:

    def __init__(self, db_path="../llm_metadata.db"):

        self.db_path = db_path

        self._create_table()

    # =========================
    # CREAR TABLA
    # =========================

    def _create_table(self):

        conn = sqlite3.connect(self.db_path)

        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS llm_usage (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
                       
            model_provider TEXT NOT NULL,
            model_name TEXT NOT NULL,
            input_tokens INTEGER NOT NULL,
            output_tokens INTEGER NOT NULL,
            reasoning_tokens INTEGER NOT NULL,

            cache_hit_tokens INTEGER NOT NULL,
            cache_miss_tokens INTEGER NOT NULL,

            total_tokens INTEGER NOT NULL,
            input_string TEXT NOT NULL,    
            created_at TEXT NOT NULL 
        )
        """)

        conn.commit()

        conn.close()

    # =========================
    # GUARDAR METADATA
    # =========================

    def save_metadata(self, response):

        usage = response.usage_metadata
        metadata = response.response_metadata

        created_at = datetime.utcnow().isoformat()

        model_provider = metadata.get("model_provider")

        model_name = metadata.get("model_name")

        input_tokens = usage.get("input_tokens", 0)

        output_tokens = usage.get("output_tokens", 0)

        reasoning_tokens = (
            metadata
                .get("token_usage", {})
                .get("completion_tokens_details", {})
                .get("reasoning_tokens", 0)
        )

        cache_hit_tokens = (
            metadata
                .get("token_usage", {})
                .get("prompt_cache_hit_tokens", 0)
        )

        cache_miss_tokens = (
            metadata
                .get("token_usage", {})
                .get("prompt_cache_miss_tokens", 0)
        )

        total_tokens = usage.get("total_tokens", 0)

        conn = sqlite3.connect(self.db_path)

        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO llm_usage (
            created_at,
            model_provider,
            model_name,
            input_tokens,
            output_tokens,
            reasoning_tokens,
            cache_hit_tokens,
            cache_miss_tokens,
            total_tokens
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            created_at,
            model_provider,
            model_name,
            input_tokens,
            output_tokens,
            reasoning_tokens,
            cache_hit_tokens,
            cache_miss_tokens,
            total_tokens
        ))

        conn.commit()

        conn.close()


    def save_metadata_dict(self, response):
        
        data =  response.get("data", {})
        
        input_string = response.get("input_string", "")
        usage = data.get("usage_metadata", {})
        metadata = data.get("response_metadata", {})
        
    
        if (usage is None or metadata is None):
            print("metadata is null")
            return
        
        created_at = datetime.utcnow().isoformat()

        model_provider = metadata.get("model_provider")
        model_name = metadata.get("model_name")
        input_tokens = usage.get("input_tokens", 0)
        output_tokens = usage.get("output_tokens", 0)

        
        
        reasoning_tokens = (
            metadata
                .get("token_usage", {})
                .get("completion_tokens_details", {})
                .get("reasoning_tokens", 0)
        )

        cache_hit_tokens = (
            metadata
                .get("token_usage", {})
                .get("prompt_cache_hit_tokens", 0)
        )

        cache_miss_tokens = (
            metadata
                .get("token_usage", {})
                .get("prompt_cache_miss_tokens", 0)
        )

        total_tokens = usage.get("total_tokens", 0)

        conn = sqlite3.connect(self.db_path)

        if (model_name is None or model_provider is None):
            print("model_name is null")
            return
        
        pprint({
            "model_provider": model_provider,
            "model_name": model_name,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "reasoning_tokens": reasoning_tokens,
            "cache_hit_tokens": cache_hit_tokens,
            "cache_miss_tokens": cache_miss_tokens,
            "total_tokens": total_tokens,
            "input_string":input_string,
            "created_at": created_at,
            "input_string":input_string,
        })
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO llm_usage (
            created_at,
            input_string,
            model_provider,
            model_name,
            input_tokens,
            output_tokens,
            reasoning_tokens,
            cache_hit_tokens,
            cache_miss_tokens,
            total_tokens
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            created_at,
            input_string,
            model_provider,
            model_name,
            input_tokens,
            output_tokens,
            reasoning_tokens,
            cache_hit_tokens,
            cache_miss_tokens,
            total_tokens
        ))

        conn.commit()

        conn.close()