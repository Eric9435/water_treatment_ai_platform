from asyncua import Client
import asyncio

from core.realtime.data_buffer import global_buffer


async def read_opcua(url: str, node_ids: list[str]):
    async with Client(url=url) as client:
        while True:
            record = {}
            for node_id in node_ids:
                node = client.get_node(node_id)
                val = await node.read_value()
                record[node_id] = val

            global_buffer.add(record)
            await asyncio.sleep(1)
