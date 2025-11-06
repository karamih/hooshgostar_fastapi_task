import json
from app.db.connection import get_db_pool
from app.schemas.observations import Observation, ObservationCreate, ObservationUpdate


class ObservationRepository:

    async def create(self, payload: ObservationCreate) -> Observation:
        pool = get_db_pool()
        async with pool.acquire() as conn:
            instance = await conn.fetchrow(
                """
                INSERT INTO observations (code, metric_value, description, metadata, is_valid)
                VALUES ($1, $2, $3, $4, $5)
                RETURNING id, code, metric_value, description, metadata, is_valid, created_at
                """,
                payload.code,
                payload.metric_value,
                payload.description,
                json.dumps(payload.metadata),
                payload.is_valid,
            )
        return Observation(**dict(instance))

    async def get_all(self) -> list[Observation]:
        pool = get_db_pool()
        async with pool.acquire() as conn:
            instances = await conn.fetch(
                "SELECT id, code, metric_value, description, metadata, is_valid, created_at FROM observations ORDER BY id"
            )
        return [Observation(**dict(instance)) for instance in instances]

    async def get_by_id(self, id: int) -> Observation | None:
        pool = get_db_pool()
        async with pool.acquire() as conn:
            instance = await conn.fetchrow(
                "SELECT id, code, metric_value, description, metadata, is_valid, created_at FROM observations WHERE id = $1",
                id,
            )
        return Observation(**dict(instance)) if instance else None

    async def update(self, id: int, payload: ObservationUpdate) -> Observation | None:
        fields = []
        values = []
        idx = 1
        if payload.code is not None:
            fields.append(f"code = ${idx}")
            values.append(payload.code)
            idx += 1
        if payload.metric_value is not None:
            fields.append(f"metric_value = ${idx}")
            values.append(payload.metric_value)
            idx += 1
        if payload.description is not None:
            fields.append(f"description = ${idx}")
            values.append(payload.description)
            idx += 1
        if payload.metadata is not None:
            fields.append(f"metadata = ${idx}::jsonb")
            values.append(json.dumps(payload.metadata))
            idx += 1
        if payload.is_valid is not None:
            fields.append(f"is_valid = ${idx}")
            values.append(payload.is_valid)
            idx += 1

        if not fields:
            return await self.get_by_id(id)

        set_clause = ", ".join(fields)
        pool = get_db_pool()
        async with pool.acquire() as conn:
            instance = await conn.fetchrow(
                f"""
                UPDATE observations
                SET {set_clause}
                WHERE id = ${idx}
                RETURNING id, code, metric_value, description, metadata, is_valid, created_at
                """,
                *values,
                id,
            )
        return Observation(**dict(instance)) if instance else None

    async def delete(self, id: int) -> bool:
        pool = get_db_pool()
        async with pool.acquire() as conn:
            res = await conn.execute("DELETE FROM observations WHERE id = $1", id)
        return res.startswith("DELETE") and int(res.split()[-1]) > 0
