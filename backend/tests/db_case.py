"""Shared disposable PostgreSQL schema for database-backed tests."""
import unittest
import uuid

from services import pgvector_client as db


class DatabaseTestCase(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.schema = "dkm_test_" + uuid.uuid4().hex
        self.connect = db.get_conn
        conn = await self.connect()
        await conn.execute(f'CREATE SCHEMA "{self.schema}"')
        await conn.close()

        async def connect_isolated():
            conn = await self.connect()
            await conn.execute(f'SET search_path TO "{self.schema}"')
            return conn

        self.isolated = connect_isolated
        conn = await self.isolated()
        await conn.execute("CREATE TABLE app_users (id BIGINT PRIMARY KEY); INSERT INTO app_users VALUES (1),(2)")
        await conn.close()

    async def asyncTearDown(self):
        conn = await self.connect()
        try:
            await conn.execute(f'DROP SCHEMA "{self.schema}" CASCADE')
        finally:
            await conn.close()
